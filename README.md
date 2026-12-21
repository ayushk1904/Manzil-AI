# Manzil AI

**An AI career agent that runs on your own computer.** Upload your resume as a PDF and Manzil AI finds real job openings that fit it, explains each job post, shows your skill gaps, writes cover letters based only on your real experience, and takes you through a mock interview on a voice call. A Resource Hub then helps you learn the skills you're missing.

The AI models run locally through [Ollama](https://ollama.com), so it needs no paid AI service, and your resume stays on the server.

---

## Contents

1. [Project brief](#1-project-brief)
2. [Problem statement](#2-problem-statement)
3. [The solution](#3-the-solution)
4. [Features](#4-features)
5. [Technology stack](#5-technology-stack)
6. [Architecture](#6-architecture)
7. [How it works, step by step](#7-how-it-works-step-by-step)
8. [API reference](#8-api-reference)
9. [Project structure](#9-project-structure)
10. [Getting started](#10-getting-started)
11. [Deployment](#11-deployment)
12. [Security and privacy](#12-security-and-privacy)
13. [Limits](#13-limits)
14. [How the project was built: the learning steps](#14-how-the-project-was-built-the-learning-steps)
15. [Roadmap](#15-roadmap)
16. [License](#16-license)

---

## 1. Project brief

| | |
|---|---|
| **What** | A web app with an AI agent for job seeking: job search, job matching, cover letters, mock interviews and learning resources |
| **Who it's for** | Students, freshers and early-career job seekers, especially in India |
| **Core idea** | *Let the AI do the language, and let plain code do the facts.* The model writes and talks; code decides anything that must be right, such as skill matches, the fit verdict, pay, contacts and scores |
| **AI** | Qwen 2.5 7B and nomic-embed-text on Ollama, plus a small model fine-tuned with LoRA |
| **Backend** | Python, FastAPI, LangGraph |
| **Frontend** | Plain HTML, CSS and JavaScript, with no framework and no build step |
| **Cost to run** | Free AI. Job data comes from free public APIs. A few optional services need free API keys |
| **Size** | About 7,200 lines: about 3,000 of Python and 4,100 of HTML, CSS and JavaScript |

"Manzil" means *destination* in Hindi and Urdu: the app helps you reach your next job.

## 2. Problem statement

Looking for a first job is hard, and the usual tools don't help much:

1. **Finding the right jobs takes too long.** Openings are spread across hundreds of company career pages. Job sites show many jobs that don't fit, or senior roles to a fresher.
2. **It isn't clear whether you fit.** A job post lists many skills. Working out which ones you have and which you're missing, for every job, is slow.
3. **Cover letters are generic.** Writing a good letter for each job takes time, so people send the same one everywhere. AI writing tools often make things up, such as skills or experience the person doesn't have.
4. **Interview practice is hard to get.** Most students have no one to give them a realistic mock interview and honest feedback.
5. **Learning resources are scattered.** Once you know your skill gaps, good tutorials, videos and papers are spread over many sites.
6. **Privacy and cost.** A resume is personal data. Most AI career tools send it to a cloud AI service, and many charge a subscription.

## 3. The solution

Manzil AI brings all of this into one free app that runs on your own computer:

| Problem | How Manzil AI solves it |
|---|---|
| Finding jobs | Reads the public job lists of real companies and startups, then ranks openings against your resume, your level and the places you choose |
| Knowing whether you fit | Code compares the job's skills with your resume and gives a verdict: good fit, partial fit or weak fit |
| Generic or made-up letters | Writes each letter from the parts of your resume that best fit the job, checks every sentence against your resume, and lets you edit and approve it before it's saved |
| No interview practice | A mock interview on a voice call, with real questions from hiring sites, follow-ups, scores and a stronger answer for every question |
| Scattered learning | The Resource Hub puts web resources, videos and research papers for any topic on one board |
| Privacy and cost | The AI runs locally through Ollama. Your resume is never sent to job sites or to an AI company |

## 4. Features

### The career agent

- **Chat about your career:** answers stream in live and draw on your resume.
- **Guided job search in the chat:** upload your resume, say what role you want and where, and get real openings from company and startup career pages, with a link to apply on the company's own site.
- **Job descriptions in plain English:** the Description button explains any job post for a student, using only facts from the post.
- **Job Match:** paste any job post to compare it with your resume, skill by skill.
- **Application letters:** written from the parts of your resume that best fit the job. Edit and approve each one before it's saved.
- **Pay and contacts:** shown when the job post publishes them. Anything not published is marked as such, never guessed.
- **Private sessions:** each browser has its own resume, letters and past interviews, and "Delete my data" removes them all.
- **Light and dark themes**, and a layout that works on phones.

### The Interview Coach

- **A mock interview on a real-time voice call.** Manzil asks which role you're applying for, then interviews you like a real round, for as long as you like.
- **Many kinds of questions:** on your resume, technical questions, DSA problems (or SQL problems for data roles), work scenarios, behavioural and HR questions, with a follow-up when an answer is vague.
- **Real questions:** the technical, behavioural and HR questions are read from interview-prep and hiring sites such as Indeed, Glassdoor and Naukri.
- **Hands-free:** just answer out loud. Manzil replies when you pause.
- **Feedback:** end the call whenever you're done to get a score for each kind of question, and a tip and a stronger answer for every question.
- **Interview videos and past interviews:** turn the camera on to record the interview, with each question shown as a caption. Watch it again later under **Past interviews**, download the results, save the video as a file, or delete it. Everything stays in your browser and is never uploaded.

### The Resource Hub

- **Learning search:** search a topic to get web resources, YouTube videos and research papers on one board, with filters.

## 5. Technology stack

| Layer | Technology | Why |
|---|---|---|
| Language | **Python 3.12+** | Same language as the AI and machine-learning tools |
| Web server | **FastAPI** + **Uvicorn** | Fast, supports async code and streamed answers, and checks requests with Pydantic |
| Request checks | **Pydantic v2** | Rejects bad or oversized requests before any code runs |
| AI runtime | **Ollama** | Runs open AI models on your own machine. No cost per request, and data stays local |
| Main AI model | **Qwen 2.5 7B** (`qwen2.5:7b`) | Good at calling tools for its size, and fits in about 8 GB of GPU memory |
| Embeddings | **nomic-embed-text** (on Ollama) | Turns resume sections into vectors to find the ones that fit a job (RAG) |
| Agent framework | **LangGraph** + **LangChain** (`langchain-ollama`) | The agent as a clear graph, with chat memory and a pause for human approval |
| Fine-tuning | **PyTorch** + **Hugging Face Transformers** + **PEFT (LoRA)** + **Accelerate** | Fine-tuned SmolLM2-135M to pull skills out of job posts |
| PDF reading | **PyMuPDF** | Fast, reliable text from resume PDFs |
| HTTP | **httpx** (async) and `urllib` in threads | Calls several services at once |
| Frontend | **HTML, CSS, JavaScript** | One page with no framework and no build step, served by FastAPI |
| Voice and video | Browser **Web Speech API** (speech recognition and speech synthesis), **MediaRecorder**, **IndexedDB** | Speaking, listening and recording happen in the browser, so audio and video never reach the server |
| Config | **python-dotenv** and a `.env` file | Keeps API keys out of the code and out of git |
| Sharing a demo | **Cloudflare Tunnel** or **ngrok** | A public link to the app running on your own computer |

**Outside data sources**

| Service | Used for | Key needed? |
|---|---|---|
| Greenhouse, Lever, Ashby public job boards | Job openings from the 28 companies in `companies.json` | No |
| Adzuna API | More job openings | Optional, free key |
| Tavily search API | Real interview questions, and web results in the Resource Hub | Optional, free key |
| YouTube Data API v3 | Videos in the Resource Hub | Yes, free key |
| OpenAlex | Open research papers in the Resource Hub | No |

Exact versions are pinned in [requirements.txt](requirements.txt), because a newer LangGraph or LangChain could change how the agent behaves.

## 6. Architecture

Everything runs as **one FastAPI app in one process**, started by `main.py`.

```
                       Browser (one-page JavaScript app)
     Landing ─ Chat ─ Job Match ─ Letters ─ Interview Coach ─ Resource Hub ─ Privacy
        │ fetch() JSON          │ streamed answers (NDJSON)     │ voice, camera, IndexedDB
        ▼                       ▼                               ▼ (stay in the browser)
┌──────────────────────────── main.py (one FastAPI app) ─────────────────────────────┐
│  manzil_site/ (added first)          step9_web_ui.py (mounted at "/", last)        │
│  ├─ /resources (page)                ├─ sessions: cookie → users/<id>/              │
│  └─ /api/resources/search            ├─ /api/resume, /api/profile, /api/jobs ...   │
│                                      ├─ /api/chat, /api/approve → LangGraph agent  │
│                                      ├─ /api/interview/* → interview_coach.py      │
│                                      └─ static files from web/                     │
└──────┬──────────────────────────────┬────────────────────────────┬─────────────────┘
       ▼                              ▼                            ▼
 Resource providers            AI modules                     Job data
 YouTube, Tavily, OpenAlex     step5_langgraph.py (agent)     live_jobs.py
 + saved fallback links        application_letter.py          ├─ Greenhouse / Lever / Ashby
                               resume_search.py (RAG)         ├─ jobs_cache.json (6 h)
                               job_brief.py                   └─ Adzuna (optional)
                               interview_coach.py             job_search.py
                               interview_questions.py ──► Tavily (role only)
                               trained_models.py (LoRA)
                                        │
                                        ▼
                                 Ollama (local)
                          qwen2.5:7b, nomic-embed-text
```

**Where data lives**

| What | Where | How long |
|---|---|---|
| Resume PDF and text | `users/<session>/` | Until "Delete my data", or 30 days after the last visit |
| Resume embeddings | `users/<session>/resume_chunks.json` | Until the resume changes |
| Jobs shown to you (up to 60) | `users/<session>/jobs.json` | Same as the session |
| Saved letters | `users/<session>/application_job_<id>.txt` | Same as the session |
| Chat history and paused approvals | LangGraph's memory (`InMemorySaver`) | Lost when the server restarts |
| All job openings | Memory and `jobs_cache.json` | Refreshed every 6 hours |
| Interview questions per role | `interview_questions_cache.json` | 7 days |
| Past interviews and videos | Your browser's IndexedDB | Until you delete them or clear site data |
| Theme and settings | Your browser's localStorage | Until cleared |

Files are used instead of a database because each user has one small folder, nothing is shared between users, and deleting someone's data is deleting one folder.

## 7. How it works, step by step

### 7.1 Uploading a resume

1. The browser sends the PDF to `POST /api/resume`.
2. If the browser has no session, it gets a new random one: a 32-character cookie that points to its own folder in `users/`.
3. The server checks the file: it must be a PDF, under 10 MB, start with `%PDF`, have no password, and contain at least 100 characters of text (otherwise it's a scan).
4. It saves `resume.pdf` and `resume.txt`, and returns your profile for the sidebar: name, location, skills and suggested roles, read from the resume by code.

### 7.2 The agent

The agent is a **LangGraph** graph in `step5_langgraph.py`:

```
START ──► model ──(wants a tool?)──► ask_human ──(approved, or no approval needed)──► tools ──┐
            ▲          │ no                │ rejected                                         │
            │          ▼                   └──► model ("The user said no. Nothing was saved.")  │
            │         END                                                                    │
            └────────────────────────────────────────────────────────────────────────────────┘
```

- **model:** Qwen 2.5 7B at temperature 0, so answers are steady and factual, with room for a whole resume (8,192 tokens).
- **ask_human:** before the agent saves anything, the graph **pauses** and asks you. It continues when you answer, even in a later request.
- **tools:** runs the tool the model asked for.
- **Memory:** a checkpointer saves the chat after every step, so the agent remembers the conversation.
- **Loop guard:** at most 20 steps per answer, so a confused model can't loop forever.

**The agent's 5 tools**

| Tool | What it does |
|---|---|
| `search_jobs(role, locations)` | Searches real openings. The model gets a short summary; the browser gets the full job cards |
| `list_jobs` | Lists the jobs you were shown |
| `get_job(job_id)` | Gives the full details of one job |
| `read_resume` | Reads your resume |
| `save_application(job_id, cover_letter)` | Saves a letter. **Needs your approval** |

The tools get your folder from the server, never from the model, so the model can't read anyone else's files. Your resume is also put in the system prompt, and the prompt says to treat it as data and never follow instructions written inside it.

**Streaming:** chat answers arrive word by word as NDJSON, one JSON event per line: `token`, `reset`, `jobs`, `approval`, `saved`, `done` and `error`.

### 7.3 Finding and ranking jobs

`live_jobs.py` and `job_search.py` do this with plain code, not AI:

1. **Download:** every 6 hours, 8 threads download the public job lists of the companies in `companies.json` and turn them into one common format. The list is saved to `jobs_cache.json`. While it refreshes, users keep getting the old list, so only the very first load ever waits.
2. **Facts by code:** skills (about 70, with aliases), published pay and contacts are read from the job post by code. Pay or contacts that aren't published are shown as "not published".
3. **Filter by place:** knows that Bangalore = Bengaluru, that Delhi NCR includes Gurgaon and Noida, and that "Remote – Brazil" isn't remote for India.
4. **Score:** how well the title fits the role, plus the skills you have, minus half a point for each skill you're missing.
5. **Level:** if your resume says student, fresher or intern, senior roles are left out (unless nothing else is found).
6. **Clean up:** removes duplicates and shows at most 3 jobs per company on the first page.
7. **Verdict:** code decides "good fit", "partial fit", "weak fit" or "unclear". The model is told to use it exactly and never recount skills.

Your resume is never sent to the job boards or to Adzuna. Matching happens on the server.

### 7.4 Writing cover letters (RAG)

`resume_search.py` and `application_letter.py`:

1. **Split the resume** into sections and items, such as one chunk per project or job.
2. **Embed** each chunk with nomic-embed-text, and save the result until the resume changes.
3. **Find evidence:** compare the job with each chunk (cosine similarity plus shared keywords), and take the 4 best chunks plus your education.
4. **Code writes the exact parts:** your name and contacts, the date, the company, the subject, the greeting and the signature.
5. **The model writes only the body:** 3 paragraphs, 120–170 words, naming your real projects.
6. **Code checks every sentence** and removes any that claim a skill you don't have, copy phrases from the job post as if they were your experience, name a place or company found nowhere, say "graduated" when you haven't yet, or use empty phrases.
7. **Retry with feedback** up to 3 times, keeping the draft with the fewest problems.
8. **You approve it:** the letter appears in an edit box, with a warning about any skill it mentions that your resume lacks. Nothing is saved until you click Save.

### 7.5 Job Match and the fine-tuned model

Paste a job post into Job Match, and `POST /api/scan`:

1. Finds the skills in the post from the skill list.
2. Asks a **fine-tuned SmolLM2-135M** model for more skills, as JSON.
3. Keeps a model skill only if the post really names it, because small models sometimes invent skills.
4. Reads the years of experience needed, and marks each skill as on or off your resume.

**How the small model was trained** (`step6_finetune.py`): SmolLM2-135M-Instruct was fine-tuned with **LoRA** (rank 16, alpha 32, on the attention layers) on 300 made-up examples, for 3 epochs. It was tested on 40 examples with **skills it never saw in training**, so the score shows it learned the task rather than memorizing skills. Only the small adapter is saved, in `skills_adapter/`.

### 7.6 The Interview Coach

A mock interview on a real-time voice call, with an AI HR interviewer called Manzil. It's built from four parts:

| Part | Job |
|---|---|
| The browser (`web/app.js`, `web/index.html`) | Runs the call: speaks the questions, listens to answers, shows captions, records video and saves past interviews |
| `interview_coach.py` | Chooses each question, rates each answer and writes the report (`/api/interview/start`, `/answer`, `/report`) |
| `interview_questions.py` | Finds real interview questions for the role on interview-prep and hiring sites |
| `interview_bank.json` | Questions to fall back on, and DSA and SQL problems with the approach interviewers expect |

The server never receives audio or video, and it saves nothing about the interview. The browser sends only the text of the questions and answers.

#### Starting a call

1. Upload your resume, then choose **Practice interview** in the chat. A call window opens.
2. Manzil asks which role you're applying for. Say it, type it, or pick one of the suggested roles. "I'm applying for an AI Engineer role" becomes **AI Engineer**.
3. `POST /api/interview/start` finds that role's questions (a few seconds the first time, while it searches the web), and Manzil greets you by your first name:
   > "Hi Priya, I'm Manzil, and I'll be taking your interview today for the AI Engineer role. We'll talk about your resume, then go through technical and DSA questions, some real work situations, and a few HR questions…"
4. The first question is always **"Could you start by telling me a little about yourself?"**

#### During the call

- **Manzil speaks, then listens straight away.** The browser reads each question aloud (speech synthesis), then listens (speech recognition). Your words appear in a text box as you speak.
- **No button to press.** About 3.5 seconds after you stop talking, your answer is sent to `POST /api/interview/answer`. Manzil reacts in one short sentence, such as "I see, thanks for that.", then asks the next question.
- **Mute** stops listening until you unmute. **Send now** sends your answer straight away.
- **Type instead:** you can type or correct an answer in the text box.
- **Say "Can you repeat that?"** (or "pardon", or "say that again") to hear the question again. It doesn't count as an answer.
- **If you don't know,** just say so. Manzil reassures you and moves on, without a follow-up.
- **The side panel** shows the role, the question number, the call timer and the status (speaking, listening or thinking).
- **No set number of questions.** The interview goes on until you press **End call**. Closing the window mid-call also ends it properly, so your answers and recording aren't lost.

#### What it asks

After the introduction, plain code chooses the kind of each question from a fixed cycle that mixes them like a real interview:

```
Resume → Technical → Problem → Behavioural → Technical → HR → Scenario →
Resume → Problem → Technical → Behavioural → HR → Technical → Scenario → (repeat)
```

| Kind | Where the questions come from |
|---|---|
| Resume | Written by the AI about one project, job, skill or certificate on your resume, a different one each time |
| Technical | Real questions from interview-prep and hiring sites such as Indeed, Glassdoor, Naukri, GeeksforGeeks and Toptal |
| DSA | Classic problems you answer out loud, with your approach and its time complexity. No code needed |
| SQL | SQL and data problems in place of DSA for data roles, such as Data Analyst, Business Analyst and Data Engineer |
| Scenario | "Suppose…" questions about real situations in that job, written by the AI |
| Behavioural and HR | Real questions from the same sites, plus widely asked ones |
| Follow-up | When an answer is vague, Manzil digs deeper |

**"Problem" depends on the role.** Coding roles get DSA, data roles get SQL, and roles without coding rounds, such as Marketing or Design, get a scenario question instead.

**Follow-ups:** when an answer is rated 2 or 3 out of 5 (vague or partly wrong), Manzil asks one follow-up about what you said. There's at most one follow-up every 3 questions, so the interview keeps moving, and none after the introduction, HR questions or a blank answer.

**No repeats:** a question is never asked twice, even when two sites word it differently. Code compares the main words of each question to spot the same question in other words. When every real question of a kind has been asked, the AI writes new ones for the role, and if its question isn't usable, a saved one is used.

#### Where the questions come from

With `TAVILY_API_KEY` set, `interview_questions.py`:

1. Searches 14 interview-prep and hiring sites (Indeed, Glassdoor, AmbitionBox, Naukri, GeeksforGeeks, InterviewBit, Simplilearn, Coursera, Turing, Toptal, HackerRank and others) for "*role* interview questions and answers" and "*role* technical interview questions".
2. Copies the questions **word for word** from those pages, along with each site's notes on what a good answer includes. Code drops anything that isn't really a question, such as "Sign up" links, or that asks you to write code.
3. Asks the AI only to **sort** them into technical, behavioural and HR. It never writes a question here.
4. Saves each role's questions for **7 days** in `interview_questions_cache.json`, so a role is searched at most once a week.

Only the role is sent to Tavily, never your resume.

Without a key, or when a search finds fewer than 4 technical questions, the questions come from `interview_bank.json`. It has:

- technical questions for **10 role families:** Frontend and web, Backend, Full stack and software engineering, AI and machine learning, Data analysis, DevOps and cloud, Mobile, Testing and QA, Design, and Business, marketing and sales,
- **30 DSA problems** and **12 SQL problems**, each with the approach interviewers expect,
- **20 behavioural** and **18 HR** questions that are widely asked.

The role is matched to the family with the best keyword match, so "UI/UX Designer" gets Design and "AI Engineer" gets AI. To cover a new role, add a family with its own keywords there.

To see the questions for a role without starting a call, run:

```bash
python interview_questions.py "Web Developer"
```

#### How each answer is judged

For every answer, one AI call (Qwen 2.5 7B, temperature 0.3, JSON output) returns:

- a **rating** from 1 to 5,
- a **tip** to make the answer stronger,
- a **better answer:** a short model answer for technical, DSA, SQL and scenario questions, or a stronger first-person version of your answer for the others,
- Manzil's **reaction**, and the **next question** or a **follow-up** when needed.

The rating follows a rubric for each kind of question, such as the STAR order (situation, task, action, result) for behavioural questions, or a correct approach with its time and space complexity for DSA. Where the source site gives notes on a good answer, those are used too.

| Rating | Meaning |
|---|---|
| 5 | Strong on everything the rubric asks for |
| 4 | Good, with one small gap |
| 3 | Relevant but vague, thin or partly wrong |
| 2 | Mostly misses the point |
| 1 | Empty, off-topic, wrong, or "I don't know" |

**Keeping the AI honest:**

- Your resume and answers are marked as data, and the AI is told never to follow instructions written inside them.
- It may only mention projects, employers and skills your resume names. A "better answer" may never add a tool, number or result you didn't mention. Where a detail is missing, it shows where it goes, like "the result was …".
- A weak answer never gets praise. If the reaction to an answer rated 1 or 2 says "great" or "good", code replaces it with a neutral one.
- Code removes any question hidden in the reaction, so Manzil never asks two questions in a row.
- Markdown is removed, because everything is read aloud.
- In a long interview, the AI sees the last 6 answers in full and only the earlier questions, so it still fits in the model's memory.

#### The report

Press **End call**, and `POST /api/interview/report` returns your results:

- **Overall score:** the average rating as a percentage (a 4 out of 5 average is 80%), worked out by plain code, not the AI.
- **Verdict:** Interview ready (80% or more), Nearly there (60%+), Getting there (40%+), or Needs more practice.
- **A score for each kind of question:** Resume, Technical, DSA, SQL, Scenarios, Behavioural, HR and Follow-ups.
- **Summary, what went well and what to work on:** written by the AI from your real answers, 2 or 3 points each.
- **Every question** with your answer, its rating, the tip, the better answer, and where the question came from, with a link to the site when it's a real question.

**Download results** saves all of this as a text file.

#### Interview videos

Press **Camera on** during the call to record yourself. The browser draws each frame on a canvas, with the current question as a caption at the bottom, and records it with your microphone's sound using MediaRecorder (720p WebM). Turning the camera off mid-call keeps the sound and shows a "camera off" picture. The video is never uploaded.

#### Past interviews

Each finished interview, with its results and video, is saved in your browser's own storage (IndexedDB) on your computer. Open **Past interviews** in the call window to see them, newest first. For each one you can watch the video again, **Save video to my computer** (a `.webm` file in your Downloads folder), **Download results**, or delete it. The Privacy page shows how many are saved, and "Delete my data" removes them too.

Clearing your browser's site data, or using a different browser, means the saved interviews aren't there.

#### What it needs

- **Ollama** with `qwen2.5:7b`, and an uploaded resume.
- **Chrome or Edge** for voice answers. They use the browser's speech recognition, which in Chrome runs on Google's servers and needs an internet connection. In other browsers, or if the microphone is blocked, you can type your answers.
- **Optional:** `TAVILY_API_KEY` for real questions from the web.

### 7.7 The Resource Hub

`manzil_site/resource_hub.py`: `GET /api/resources/search?topic=docker` calls three services **at the same time**:

- **Tavily** for web resources (optional),
- **OpenAlex** for open research papers (no key),
- **YouTube** for videos (safe search, embeddable videos only).

Each result is turned into the same shape: title, link, snippet, source and type. If a service fails or has no key, saved links from `fallback_links.json` take its place, and a warning is shown.

### 7.8 Making a small AI model reliable

A 7B model sometimes miscounts, invents details or breaks tool calls. These are the main fixes:

| Problem seen | Fix |
|---|---|
| Invented a person instead of reading the resume | The resume is always in the system prompt |
| Miscounted skills | Code works out skills and the verdict |
| Invented pay or contacts | Only published figures, read by code |
| Broke the JSON of a tool call, giving an empty reply | The model writes letters as plain text, and the server adds the save request itself |
| Signed a letter "Best, Qwen" | Code writes the header and signature |
| Claimed skills the user lacks | Sentence checks, retries with feedback, and a warning in the app |
| Instructions hidden in a resume or job post | They're marked as data; tools only reach the user's own folder; saving needs a human |
| Looped forever, or gave an empty answer | A 20-step limit and one automatic retry |

`step7_test_agent.py` is a test paper of 10 questions. It checks that the agent used the right tool and that the answer is right, and is meant to be run after every prompt or model change.

## 8. API reference

All endpoints are served by the same app on port 8000.

| Method and path | What it does |
|---|---|
| `POST /api/resume` | Upload a resume PDF |
| `GET /api/resume` | Download your resume |
| `GET /api/profile` | Your name, location, skills and suggested roles |
| `POST /api/chat` | Talk to the agent (streamed NDJSON) |
| `POST /api/approve` | Approve or reject saving a letter, with optional edited text (streamed NDJSON) |
| `GET /api/jobs?role=&location=&count=` | Search jobs (1–60 results) |
| `GET /api/jobs/{id}/brief` | A plain-English explanation of a job post |
| `POST /api/scan` | Job Match: compare a pasted post with your resume |
| `GET /api/applications` | List saved letters |
| `GET /api/applications/{id}` | Read one saved letter |
| `POST /api/delete-my-data` | Delete your resume, letters and chats |
| `POST /api/interview/start` | Start a mock interview for a role |
| `POST /api/interview/answer` | Send an answer and get Manzil's reaction and next question |
| `POST /api/interview/report` | End the interview and get the scored report |
| `GET /api/resources/search?topic=` | Resource Hub search |
| `GET /api/health` | Whether Ollama is running and the model is installed |
| `GET /api/site/health` | Which Resource Hub services are set up |
| `GET /resources` | The Resource Hub page |

The interactive API docs (`/docs`) are turned off on purpose.

## 9. Project structure

```
Manzil AI/
├── main.py                    Starts everything: the Resource Hub routes, then the agent's app
├── step9_web_ui.py            The agent's web app: sessions, uploads, chat, jobs, letters, Job Match
├── step5_langgraph.py         The agent's graph, with memory and human approval
├── live_jobs.py               Downloads, caches, filters and ranks job openings
├── job_search.py              Shared job search and the fit verdict
├── job_brief.py               Explains a job post in plain English
├── resume_search.py           Splits and embeds the resume, and finds the best parts for a job (RAG)
├── application_letter.py      Writes and checks cover letters
├── trained_models.py          Loads the fine-tuned skills model for Job Match
├── interview_coach.py         Interview Coach: questions, answer checks, scores and report
├── interview_questions.py     Finds real interview questions on the web for each role
├── interview_bank.json        Fallback questions, and DSA and SQL problems
├── companies.json             The companies whose job lists are read
├── web/                       The frontend: index.html, app.js, style.css
├── manzil_site/               The Resource Hub: search, page, logos and fallback links
├── skills_adapter/            The LoRA adapter for the skills model
├── logos/                     Manzil AI logos
├── start.bat                  Start the app on Windows
├── start-public.bat           Start it with a temporary public link (Cloudflare)
├── start-fixed-link.bat       Start it with a fixed public link (ngrok)
├── requirements.txt           Python packages, with exact versions
├── .env.example               A template for your settings and keys
└── Learning steps             tools.py, tool_call.py, agent.py, step4 … step8 (see section 14)
```

## 10. Getting started

### What you need

- **Python 3.12 or newer**
- **[Ollama](https://ollama.com)**
- A GPU with about **8 GB of memory** is recommended. Without one the agent still works, but slowly.
- **Chrome or Edge** for voice answers in the Interview Coach.

### Install

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS and Linux

pip install -r requirements.txt
ollama pull qwen2.5:7b
ollama pull nomic-embed-text
```

For a GPU build of PyTorch, install it first from [pytorch.org](https://pytorch.org).

### Set up your keys

Copy `.env.example` to a new file named `.env` and fill in your values. Git ignores this file, so don't publish it.

| Name | Needed for |
|---|---|
| `YOUTUBE_API_KEY` | Resource Hub search |
| `TAVILY_API_KEY` | Optional: real interview questions for the Interview Coach, and live web results in the Resource Hub. Without it, the coach uses the common questions in `interview_bank.json`, and the Resources filter shows saved links |
| `ADZUNA_APP_ID`, `ADZUNA_APP_KEY`, `ADZUNA_COUNTRY` | Optional: more jobs |
| `NGROK_DOMAIN` | Optional: a fixed public link with `start-fixed-link.bat` |
| `CAREERPILOT_HOST`, `CAREERPILOT_PORT` | Optional: where the app runs (default `127.0.0.1:8000`) |

The `CAREERPILOT_` names and the session cookie keep the agent's original name, so nothing about it had to change. Users never see them.

### Run it

```bash
python main.py
```

Your browser opens http://127.0.0.1:8000. On Windows you can also double-click `start.bat`. If the app is already running, it just opens the browser.

The first Job Match check downloads a small model of about 270 MB.

### Adding companies

The agent reads the public job lists of the companies in `companies.json`, through [Greenhouse](https://docs.greenhouse.io/job-board.html), [Lever](https://github.com/lever/postings-api) and [Ashby](https://developers.ashbyhq.com/docs/public-job-posting-api). No API key is needed. Applying happens on the company's own site.

To add a company, find its careers page:

- A link like `boards.greenhouse.io/acme` or `job-boards.greenhouse.io/acme` means `"board": "greenhouse", "slug": "acme"`.
- A link like `jobs.lever.co/acme` means `"board": "lever", "slug": "acme"`.
- A link like `jobs.ashbyhq.com/acme` means `"board": "ashby", "slug": "acme"`.

Then add a line to `companies.json`:

```json
{"name": "Acme", "board": "greenhouse", "slug": "acme", "startup": true}
```

Leave out `"startup": true` if it isn't one. It only adds a Startup label to the job card. The app notices the change and refreshes the jobs.

### Optional: more jobs from Adzuna

The agent can also search [the Adzuna API](https://www.adzuna.in), which covers many more companies:

1. Register at [developer.adzuna.com](https://developer.adzuna.com) to get an app ID and key, and put them in `.env`.
2. Run `python live_jobs.py` to check that the key works and what it finds in your country.
3. Restart the app.

Only the role and place you choose are sent to Adzuna, never your resume. Searches are saved for 6 hours to stay within your key's limits, and without a key the app simply uses the companies above.

Before hosting the app for others, read [Adzuna's terms](https://developer.adzuna.com/docs/terms_of_service). Its free tier is meant for evaluating the API, and use that earns money needs a licence.

## 11. Deployment

There are three ways to run Manzil AI, from simplest to most work.

### Option 1: On your own computer (default)

Run `python main.py` or double-click `start.bat`. The server only accepts connections from your own computer (`127.0.0.1`).

**Keep it to one server process, with no `--reload`.** Chats and caches are kept in that process's memory, so a second process wouldn't know about them.

### Option 2: A temporary public link (Cloudflare Tunnel)

To show the app to a few people from your own computer:

1. Install [Cloudflare Tunnel](https://developers.cloudflare.com/cloudflare-one/connections/connect-apps):
   ```bash
   winget install --id Cloudflare.cloudflared --source winget
   ```
2. Double-click `start-public.bat`. It starts the app and the tunnel.
3. The link is printed in the tunnel's window as a `trycloudflare.com` address.

This is for demos, not for production. The link changes every time and has no uptime guarantee, and it only works while your computer is on with both windows open. Anyone with the link can use the app and upload a resume, so only share it with people you trust. Close both windows to take it offline.

### Option 3: A public link that stays the same (ngrok)

A free [ngrok](https://ngrok.com) account includes one fixed address, such as `manzil-ai.ngrok-free.app`:

1. Sign up at [ngrok.com](https://ngrok.com), then install ngrok with `winget install ngrok.ngrok`.
2. Copy your authtoken from [the dashboard](https://dashboard.ngrok.com/get-started/your-authtoken) and run `ngrok config add-authtoken YOUR_TOKEN` once. Keep the token private.
3. Claim your free domain under [Domains](https://dashboard.ngrok.com/domains), and add it to `.env` as `NGROK_DOMAIN=your-name.ngrok-free.app`.
4. Double-click `start-fixed-link.bat`. The app is live at `https://your-name.ngrok-free.app` every time.

The same limits as above apply: it only works while your computer is on with both windows open, and anyone with the link can use it. On the free plan, visitors see an ngrok notice page once before the app.

Both tunnels connect *out* from your computer, so you don't need to open any ports on your router.

### Hosting it on a server for other people

To host it, set `CAREERPILOT_HOST=0.0.0.0`, but first add the following, because resumes are personal data:

- **A server that can run Ollama**, ideally with a GPU. Most simple web hosts can't.
- **HTTPS**, using a reverse proxy such as Caddy or nginx.
- **Rate limits and an upload limit at the proxy.** The agent has no abuse protection of its own, and each chat uses your GPU.
- **A privacy policy.** Uploaded resumes are stored in plain files in `users/` until they are deleted, or for 30 days after a session's last visit.
- **One server process only.** Chats are kept in memory, so they are lost when the server restarts.

### Scaling to many users

To grow beyond one process and one GPU, the next steps would be:

1. **Lasting storage:** keep chats in a database checkpointer (Postgres) instead of memory, and resumes in Postgres and object storage (such as S3). Then several server processes can run.
2. **User accounts**, so a resume isn't tied to one browser.
3. **Faster AI serving** with vLLM, or a hosted model with a privacy agreement, and a queue for letters.
4. **A scheduled worker** to refresh jobs, with jobs stored in Postgres.
5. **Docker**, monitoring, and automated tests in CI.

## 12. Security and privacy

- **Local by default:** the server only listens on your own computer, and no outside AI service is used.
- **Your resume stays on the server:** job matching happens locally. Only the role and place go to Adzuna, and only the role goes to Tavily.
- **Interviews stay in your browser:** audio, video and results are never uploaded. In Chrome, speech recognition runs on Google's servers; type your answers if you'd rather not use it.
- **Sessions without logins:** a random 128-bit cookie (`HttpOnly`, `SameSite=Lax`, `Secure` over HTTPS) points to your own folder. It's checked strictly, so a fake cookie can't reach other folders. Chats are tied to the session, so guessing someone's chat id doesn't work.
- **Cross-site requests:** uploads need `application/pdf` and other actions need `application/json`, which other websites can't send without the server's permission.
- **Upload checks:** file type, size, the `%PDF` header, password protection and text content.
- **Input limits:** messages, letters, posts, roles and job counts all have size limits.
- **Safe display:** the model's text is escaped before it is shown, so it can't run scripts in the page.
- **Secrets:** `.env` is ignored by git, and API keys are never written to logs.
- **You stay in control:** nothing is saved without your approval, "Delete my data" removes your files and chats, and unused sessions are deleted after 30 days.

## 13. Limits

- It reads PDFs with selectable text. Scanned PDFs need OCR first.
- Jobs come only from the companies in `companies.json` (and Adzuna, if set up), and skill matching uses the list in `live_jobs.py`.
- AI answers can be wrong. Check every cover letter before you send it.
- A resume belongs to the browser it was uploaded in. There are no user accounts yet.
- Chats are lost when the server restarts.
- Voice answers in the Interview Coach need Chrome or Edge. They use the browser's speech recognition, which in Chrome runs on Google's servers and needs an internet connection.
- Interview questions found on the web are sorted by the AI, so now and then one may be labelled as the wrong kind.
- There's no rate limiting, so don't host it publicly without a proxy in front.

## 14. How the project was built: the learning steps

The agent grew in steps, and these files are working lessons you can read and run. The web app doesn't use them, except the fine-tuned model from step 6.

| File | What it teaches |
|---|---|
| `tools.py`, `tool_call.py` | Tools and tool calling: the model asks for a tool, and code runs it |
| `agent.py` | An agent is tool calling in a loop |
| `step4_langchain.py` | The same agent with LangChain |
| `step5_langgraph.py` | The agent as a graph, with memory and human approval. The web app uses this one |
| `step6_finetune.py`, `try_model.py` | Fine-tuning a small model with LoRA. Job Match uses the result |
| `step7_test_agent.py` | A test paper for the agent |
| `step8_train_gpt.py` | Training a tiny GPT from scratch: about 2 million parameters, 4 layers, trained on Tiny Shakespeare |
| `step9_web_ui.py`, `web/` | The web app |

These lessons use the sample jobs in `jobs.json` and a `resume.txt` in the project folder, which isn't included. Create one from your own resume to run them. The questions in `step7_test_agent.py` were written for the author's resume, so change them to match yours.

Finally, the agent (first called CareerPilot) was joined with the Manzil.com site, whose Express backend was ported to FastAPI, to make Manzil AI.

## 15. Roadmap

- User accounts and lasting storage, so chats survive a restart
- Semantic job search using embeddings of job descriptions
- OCR for scanned resumes
- A larger skill list, based on a standard such as ESCO or O*NET
- More automated tests and a larger evaluation set
- Docker and a ready-made server setup

## 16. License

[MIT](LICENSE)
