"""Real interview questions for a role, for the Interview Coach.

With a Tavily key in .env, it searches interview-prep and hiring sites such as Indeed, Glassdoor, Naukri and
GeeksforGeeks, then reads the questions straight from those pages, along with the notes after each one about
what a good answer includes. The model only sorts them into kinds and leaves out the ones that don't fit. It
never writes a question, and code keeps only questions that appear word for word on a page.

Each role's questions are saved for 7 days, so a search runs at most once a week per role. Without a key, or
when the search finds too few, the questions come from interview_bank.json. Only the role is ever sent to
Tavily, never the resume.
"""
import json
import os
import random
import re
import ssl
import threading
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import httpx
import ollama

HERE = Path(__file__).parent
BANK = json.loads((HERE / "interview_bank.json").read_text(encoding="utf-8"))
CACHE = HERE / "interview_questions_cache.json"
CACHE_VERSION = 1
KEEP_SECONDS = 7 * 86400
MODEL = "qwen2.5:7b"

TAVILY_URL = "https://api.tavily.com/search"
SITES = ["indeed.com", "glassdoor.com", "glassdoor.co.in", "ambitionbox.com", "naukri.com", "geeksforgeeks.org",
         "interviewbit.com", "simplilearn.com", "coursera.org", "turing.com", "toptal.com", "hackerrank.com",
         "careerguide.com", "hirist.tech"]
QUERIES = ["{role} interview questions and answers", "{role} technical interview questions"]
RESULTS_PER_QUERY = 6
TIMEOUT_SECONDS = 45

MAX_CANDIDATES = 60         # Questions the model is asked to sort. More would not fit its memory well.
MAX_PER_KIND = 15
MIN_FROM_WEB = 4            # Fewer technical questions than this, and the bank fills in.
HINT_CHARS = 450
BANK_SOURCE = "Common interview question"

LEAD = re.compile(r"^(?:#{1,6}\s*)?(?:(?:question|q)\s*#?\s*\d+\s*[:.)\-]?\s*|\d{1,3}\s*[.):\-]\s*|[-•*▪◦]\s+)", re.IGNORECASE)
STARTS_LIKE_QUESTION = re.compile(r"^(what|why|how|when|where|which|who|can|could|would|will|do|does|did|is|are|have|"
                                  r"has|tell|describe|explain|walk|give|if|should|in your|share)\b", re.IGNORECASE)
NOT_A_QUESTION = re.compile(r"click|sign (?:up|in)|log ?in|subscribe|newsletter|cookie|download|enrol|free trial|"
                            r"our (?:course|program|platform|team|site)|this (?:article|page|guide|post)|indeed|glassdoor|"
                            r"naukri|coursera|geeksforgeeks|interviewbit|simplilearn|ambitionbox|turing|toptal|"
                            r"looking for (?:a|your next) job|post a job|frequently asked|are you hiring", re.IGNORECASE)
WRITES_CODE = re.compile(r"\b(?:write|code|implement)\s+(?:a|an|the)?\s*(?:program|function|code|query|script|class|"
                         r"algorithm)\b", re.IGNORECASE)
URL = re.compile(r"https?://\S+")
# "What is a technical interview?" is a heading for readers, not a question an interviewer asks.
ABOUT_INTERVIEWS = re.compile(r"^(?!.*\byou).*\binterview", re.IGNORECASE)
NOTE_JUNK = re.compile(r"interviewed at|interview questions|hire your next|helpful|share|report|anonymous|"
                       r"\d+ (?:answers?|questions?)|related:|see also|read more|table of contents", re.IGNORECASE)
CLEARLY_HR = re.compile(r"strength|weakness|five years|5 years|three years|salary|why do you want|why should we|"
                        r"plans for the future|motivat|learn about this job|describe yourself|about yourself", re.IGNORECASE)
BEHAVIOURAL = re.compile(r"^(tell me about a time|describe a (time|situation)|give (me )?an example|have you ever|"
                         r"how do you (handle|deal|manage|prioriti))", re.IGNORECASE)
HR = re.compile(r"why (do you want|did you|should we|are you)|strength|weakness|five years|5 years|motivat|salary|"
                r"yourself|career|plans for the future|learn about this job|about this (role|position)", re.IGNORECASE)

SORTER = """You are preparing a spoken mock interview for a {role}. Below are numbered questions copied from
interview-prep and hiring websites. Give every question exactly one label:
- "technical": tests knowledge or skill for this role, such as a concept, a tool, a difference between two things,
  or how they would solve a technical problem. "What is lazy loading?" is technical.
- "behavioural": asks about a real past situation or how they behave at work, such as "Tell me about a time...",
  "How do you handle negative feedback?" or a disagreement with a manager.
- "hr": general HR questions about motivation, strengths, weaknesses, career goals, or why this role or company.
- "skip": not for a {role}, asks them to write code, too vague to answer, a page heading, or only makes sense on
  the website.
Return JSON: {{"labels": [{{"n": 1, "kind": "technical"}}, ...]}} with one entry for every number.

Questions:
{questions}"""
KINDS = ("technical", "behavioural", "hr")
SORT_SCHEMA = {
    "type": "object",
    "properties": {"labels": {"type": "array", "items": {
        "type": "object",
        "properties": {"n": {"type": "integer"}, "kind": {"type": "string", "enum": [*KINDS, "skip"]}},
        "required": ["n", "kind"]}}},
    "required": ["labels"],
}
CONCEPT = re.compile(r"^(what is|what's|what are|explain|how does|how do .+ work|what do you know about|"
                     r"what is the difference|difference between)\b", re.IGNORECASE)

_lock = threading.Lock()
_cache = None
_misses = {}                # Roles whose search found nothing lately, so it isn't repeated for every answer.
MISS_SECONDS = 3600


def _key(text):
    return " ".join(re.findall(r"[a-z0-9+#]+", text.lower()))


QUOTES = str.maketrans({"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"', "\ufffd": "'", "\u00a0": " "})


def _clean(line):
    line = re.sub(r"[*_`]+", "", line.translate(QUOTES)).strip()
    return " ".join(LEAD.sub("", line).split())


def _question_in(line):
    text = _clean(line)
    if (20 <= len(text) <= 170 and text.endswith("?") and STARTS_LIKE_QUESTION.match(text)
            and not NOT_A_QUESTION.search(text) and not WRITES_CODE.search(text) and not ABOUT_INTERVIEWS.search(text)):
        return text[0].upper() + text[1:]
    return None


def _is_note(line):
    """A real sentence about the answer, not a heading, an advert or a line like "Interviewed at X"."""
    return (len(line.split()) >= 7 and "?" not in line and not NOT_A_QUESTION.search(line) and not NOTE_JUNK.search(line)
            and not line.istitle())


def _trim(text):
    text = " ".join(URL.sub("", text).split())
    if len(text) <= HINT_CHARS:
        return text
    cut = text[:HINT_CHARS]
    end = max(cut.rfind(". "), cut.rfind("! "))
    return cut[:end + 1] if end > 100 else cut.rsplit(" ", 1)[0] + "…"


def _site(url):
    return urllib.parse.urlsplit(url).netloc.removeprefix("www.")


def questions_from_page(text, url):
    """Every question on a page, with the text after it as a note on what a good answer includes."""
    lines = [line.strip() for line in (text or "").splitlines() if line.strip()]
    found = []
    for index, line in enumerate(lines):
        question = _question_in(line)
        if not question:
            continue
        notes = []
        for following in lines[index + 1:index + 12]:
            if _question_in(following):
                break
            following = _clean(following)
            if _is_note(following):
                notes.append(following)
            if sum(map(len, notes)) > HINT_CHARS:
                break
        found.append({"question": question, "hint": _trim(" ".join(notes)), "source": _site(url), "url": url})
    return found


def _search(query, key):
    with httpx.Client(timeout=TIMEOUT_SECONDS, verify=ssl.create_default_context()) as client:
        response = client.post(TAVILY_URL, headers={"Authorization": f"Bearer {key}"},
                               json={"query": query, "search_depth": "advanced", "max_results": RESULTS_PER_QUERY,
                                     "include_raw_content": "text", "include_domains": SITES})
    response.raise_for_status()
    return response.json().get("results", [])


def web_questions(role):
    """Questions found on the web for this role, without repeats. Empty if there is no key or the search fails."""
    key = os.environ.get("TAVILY_API_KEY")
    if not key:
        return []
    try:
        with ThreadPoolExecutor(len(QUERIES)) as pool:
            pages = [page for results in pool.map(lambda q: _search(q.format(role=role), key), QUERIES) for page in results]
    except Exception as error:                      # Not the error text, in case it holds request details.
        print(f"Interview question search failed: {type(error).__name__}")
        return []
    # One question from each page in turn, so one long page can't fill the whole list.
    per_page = [questions_from_page(page.get("raw_content") or page.get("content"), page.get("url", "")) for page in pages]
    seen, found = set(), []
    for row in range(max(map(len, per_page), default=0)):
        for questions in per_page:
            if row < len(questions) and _key(questions[row]["question"]) not in seen:
                seen.add(_key(questions[row]["question"]))
                found.append(questions[row])
    return found[:MAX_CANDIDATES]


def _sort_by_rules(found):
    kinds = {"technical": [], "behavioural": [], "hr": []}
    for item in found:
        kind = "behavioural" if BEHAVIOURAL.match(item["question"]) else "hr" if HR.search(item["question"]) else "technical"
        kinds[kind].append(item)
    return {kind: items[:MAX_PER_KIND] for kind, items in kinds.items()}


def sort_questions(role, found):
    """The model labels each question by its number, so every question kept is one from a real page."""
    # "What is a Data Analyst?" heads a section on the page. Nobody asks it in an interview for that job.
    role_words = set(_key(role).split())
    found = [item for item in found if not (
        (match := re.match(r"^what (?:is|are) (?:a |an |the )?(.{2,40})\?$", item["question"], re.IGNORECASE))
        and set(_key(match[1]).split()) <= role_words | {"development", "developer", "developers", "analysis", "engineering"})]
    kinds = {kind: [] for kind in KINDS}
    unclear = []
    for item in found:                              # Plain rules label the clear ones, which saves the model time.
        if BEHAVIOURAL.match(item["question"]):
            kinds["behavioural"].append(item)
        elif CLEARLY_HR.search(item["question"]):
            kinds["hr"].append(item)
        else:
            unclear.append(item)
    if not unclear:
        return kinds
    found = unclear
    numbered = "\n".join(f"{n}. {item['question']}" for n, item in enumerate(found, 1))
    try:
        reply = ollama.chat(model=MODEL, format=SORT_SCHEMA, options={"temperature": 0, "num_ctx": 8192},
                            messages=[{"role": "user", "content": SORTER.format(role=role, questions=numbered)}])
        labels = json.loads(reply.message.content)["labels"]
    except Exception as error:
        print(f"Interview question sorting failed, so plain rules sort them: {type(error).__name__}")
        for kind, items in _sort_by_rules(found).items():
            kinds[kind] += items
        return kinds
    used = set()
    for label in labels if isinstance(labels, list) else []:
        number, kind = label.get("n"), label.get("kind")
        if not isinstance(number, int) or not 1 <= number <= len(found) or number in used or kind not in KINDS:
            continue
        used.add(number)
        question = found[number - 1]["question"]
        # A knowledge question that isn't about the candidate is technical, whatever the model said.
        if kind != "technical" and CONCEPT.match(question) and not re.search(r"\byou", question, re.IGNORECASE):
            kind = "technical"
        kinds[kind].append(found[number - 1])
    return {kind: items[:MAX_PER_KIND * 2] for kind, items in kinds.items()}


def role_family(role):
    """The bank's role family that fits best: the one with the longest matching keyword, so "UI/UX Designer" is
    design, not web, and "React Native" is mobile. A broad family, for "developer" or "engineer", only fits when
    nothing else does, so "AI Engineer" gets the AI family."""
    lowered = role.lower()
    def fit(family):
        return max((len(word) for word in family["keywords"]
                    if re.search(rf"(?<![a-z]){re.escape(word)}(?![a-z])", lowered)), default=0)
    for group in ([f for f in BANK["families"] if not f.get("fallback")], [f for f in BANK["families"] if f.get("fallback")]):
        best = max(group, key=fit, default=None)        # On a tie, the first family in the bank wins.
        if best and fit(best):
            return best
    return None


def problem_kind(role):
    """"dsa" for coding roles, "sql" for data analysis, or "" for roles that don't get solve-it-out-loud problems.
    A role the bank doesn't know gets DSA if it sounds like engineering."""
    family = role_family(role)
    if family:
        return family.get("problems", "")
    return "dsa" if re.search(r"develop|engineer|programm|software|coder|sde", role, re.IGNORECASE) else ""


def bank_questions(role):
    """Widely asked questions for the closest role family in interview_bank.json."""
    family = role_family(role) or next(f for f in BANK["families"] if f.get("fallback"))
    as_items = lambda questions: [{"question": q, "hint": ""} if isinstance(q, str) else dict(q) for q in questions]
    with_source = lambda questions: [{**item, "source": BANK_SOURCE, "url": ""} for item in as_items(questions)]
    pools = {kind: with_source(family[kind] if kind == "technical" else BANK[kind])
             for kind in ("technical", "behavioural", "hr")}
    problems = problem_kind(role)
    if problems:
        pools[problems] = with_source(BANK[problems])
    return pools


def _load_cache():
    global _cache
    if _cache is None:
        try:
            saved = json.loads(CACHE.read_text(encoding="utf-8"))
            _cache = saved["roles"] if saved.get("version") == CACHE_VERSION else {}
        except (OSError, ValueError, KeyError):
            _cache = {}
    return _cache


def _save_cache():
    temporary = CACHE.with_suffix(f".{threading.get_ident()}.tmp")
    temporary.write_text(json.dumps({"version": CACHE_VERSION, "roles": _cache}), encoding="utf-8")
    os.replace(temporary, CACHE)


# "What are the key responsibilities of a web developer?" describes the job. It doesn't test the candidate.
ABOUT_THE_JOB = re.compile(r"\bresponsibilities of an?\b|^what does an? .{2,40} do\b|^what is the role of an?\b",
                           re.IGNORECASE)


def questions_for(role):
    """Questions for this role by kind, real ones from the web first, topped up from the bank."""
    role_key = _key(role)
    with _lock:
        saved = _load_cache().get(role_key)
    if saved and time.time() - saved["time"] < KEEP_SECONDS:
        web = saved["questions"]
    elif time.time() - _misses.get(role_key, 0) < MISS_SECONDS:
        web = {}
    else:
        web = sort_questions(role, web_questions(role))
        with _lock:
            if sum(map(len, web.values())):         # Only save a search that found something.
                _load_cache()[role_key] = {"time": time.time(), "questions": web}
                _save_cache()
            else:
                _misses[role_key] = time.time()

    bank = bank_questions(role)
    pools = {}
    for kind in ("technical", "behavioural", "hr"):
        found = [item for item in web.get(kind, []) if not ABOUT_THE_JOB.search(item["question"])]
        if kind != "technical" or len(found) < MIN_FROM_WEB:
            seen = {_key(item["question"]) for item in found}
            found += [item for item in bank[kind] if _key(item["question"]) not in seen]
        pools[kind] = found
    for kind in ("dsa", "sql"):                     # Problems to solve out loud, with the expected approach.
        if kind in bank:
            pools[kind] = bank[kind]
    return pools


FILLER_WORDS = set("a an and are as be between can could describe do does explain for give how i in is it me of on "
                   "or tell that the this to us was what when where which why will with would you your".split())


def topic_words(text):
    return set(_key(text).split()) - FILLER_WORDS


def same_question(one, other):
    """True for the same question in other words, like "What is CORS? How does it work?" and "What is CORS, and
    how does it work?" from two sites. "What is X?" and "What is Y?" are different."""
    a, b = topic_words(one), topic_words(other)
    if not a or not b:
        return _key(one) == _key(other)
    return len(a & b) / len(a | b) >= 0.6 or (min(len(a), len(b)) >= 2 and (a <= b or b <= a))


def already_asked(question, asked):
    return any(same_question(question, earlier) for earlier in asked)


def pick_new(pool, asked):
    """One question not asked yet, in any wording, chosen at random from the best few left, or None when all of
    them have been asked."""
    left = [item for item in pool if not already_asked(item["question"], asked)]
    return dict(random.choice(left[:MAX_PER_KIND])) if left else None


if __name__ == "__main__":                          # Try it: python interview_questions.py "Web Developer"
    import sys
    from dotenv import load_dotenv
    load_dotenv(HERE / ".env")
    role = " ".join(sys.argv[1:]) or "Web Developer"
    print("Problems to solve out loud:", problem_kind(role) or "none")
    for kind, items in questions_for(role).items():
        print(f"\n{kind.upper()} ({len(items)})")
        for item in items[:10]:
            print(f"  - {item['question']}  [{item['source']}]")
