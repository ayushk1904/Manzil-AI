# Manzil AI

An AI career agent that runs on your own computer, with a Resource Hub for learning new skills. Upload your resume as a PDF and it gives you job advice, skill gaps, interview practice and cover letters based on your own experience.

The AI model runs locally through [Ollama](https://ollama.com), so the agent needs no paid AI service.

## Features

**The career agent**

- **Chat about your career:** answers stream in live and draw on your resume.
- **Guided job search in the chat:** upload your resume, say what role you want and where, and get real openings from company and startup career pages, with a link to apply on the company's own site.
- **Job Match:** paste any job post to compare it with your resume.
- **Interview Coach:** a mock interview on a real-time voice call. Manzil asks which role you're applying for, then interviews you like a real round, for as long as you like: questions on your resume, technical questions, DSA problems (or SQL problems for data roles), work scenarios, behavioural and HR questions, with a follow-up when an answer is vague. The technical, behavioural and HR questions are real ones, read from interview-prep and hiring sites such as Indeed, Glassdoor and Naukri. Just answer out loud: Manzil replies when you pause. End the call whenever you're done to get a score for each kind of question, and a tip and a stronger answer for every question. Voice answers need Chrome or Edge.
- **Interview videos and past interviews:** turn the camera on during an interview to record it, with each question shown as a caption. When the call ends, the interview is saved with its results and video under **Past interviews**, where you can watch it again, download the results, save the video as a file, or delete it. Everything stays in your browser on your own device and is never uploaded.
- **Application letters:** written from the parts of your resume that best fit the job. Edit and approve each one before it's saved.
- **Pay and contacts:** shown when the job post publishes them. Anything not published is marked as such, never guessed.
- **Private sessions:** each browser has its own resume, letters and past interviews, and "Delete my data" removes them all.

**The Resource Hub**

- **Learning search:** search a topic to get resources, videos and papers on one board, with filters.

## Run it

You need Python 3.12 or newer and [Ollama](https://ollama.com). A GPU with about 8 GB of memory is recommended. Without one the agent still works, but slowly.

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS and Linux

pip install -r requirements.txt
ollama pull qwen2.5:7b
ollama pull nomic-embed-text
```

Copy `.env.example` to a new file named `.env` and fill in your values. Git ignores this file, so don't publish it. Then start the app with one command:

```bash
python main.py
```

Your browser opens http://127.0.0.1:8000. On Windows you can also double-click `start.bat`.

The first Job Match check downloads a small model of about 270 MB.

## Environment variables

| Name | Needed for |
|---|---|
| `YOUTUBE_API_KEY` | Resource Hub search |
| `TAVILY_API_KEY` | Optional: real interview questions for the Interview Coach, and live web results in the Resource Hub. Without it, the coach uses the common questions in `interview_bank.json`, and the Resources filter shows saved links. |
| `ADZUNA_APP_ID`, `ADZUNA_APP_KEY`, `ADZUNA_COUNTRY` | Optional: more jobs |
| `CAREERPILOT_HOST`, `CAREERPILOT_PORT` | Optional: where the app runs |

The `CAREERPILOT_` names and the session cookie keep the agent's original name so that nothing about it had to change. Users never see them.

## The Interview Coach

Upload your resume, then choose **Practice interview** in the chat. Manzil asks which role you're applying for, by voice or typed, and the call starts.

**How the call works**

- Manzil speaks each question, then listens straight away. Just answer out loud. About 3.5 seconds after you stop talking, your answer is sent and Manzil reacts and asks the next question. There's no button to press.
- **Mute** stops listening until you unmute. **Send now** sends straight away, and you can type an answer instead of speaking.
- Say "Can you repeat that?" to hear the question again.
- There's no set number of questions. The interview goes on until you press **End & get feedback**.

**What it asks**

After "Tell me about yourself", the questions rotate through these kinds, like a real interview:

| Kind | Where the questions come from |
|---|---|
| Resume | Written by the AI about one project, job, skill or certificate on your resume, a different one each time |
| Technical | Real questions from interview-prep and hiring sites such as Indeed, Glassdoor, Naukri, GeeksforGeeks and Toptal |
| DSA | Classic problems you answer out loud, with your approach and its time complexity. No code needed |
| SQL | SQL and data problems in place of DSA for data roles, such as Data Analyst, Business Analyst and Data Engineer |
| Scenario | "Suppose…" questions about real situations in that job |
| Behavioural and HR | Real questions from the same sites, plus widely asked ones |
| Follow-up | When an answer is vague, Manzil digs deeper, at most once every 3 questions |

Roles without coding rounds, such as Marketing or Design, get scenario questions instead of DSA. A question is never asked twice, even when two sites word it differently. When every real question of a kind has been asked, the AI writes new ones for the role.

**How it's scored**

The AI rates each answer from 1 to 5 against what a strong answer to that kind of question includes, such as the STAR order for behavioural questions or the right approach and complexity for DSA. Where the source site gives notes on a good answer, those are used too. The score is the average rating as a percentage, worked out by plain code, overall and for each kind of question. Every answer gets a tip, and a model answer or a stronger version of yours.

**Where the questions come from**

With `TAVILY_API_KEY` set, `interview_questions.py` searches interview-prep and hiring sites for the role and copies the questions word for word from those pages. The AI only sorts them into kinds. Each role's questions are saved for 7 days in `interview_questions_cache.json`, so a role is searched at most once a week. Only the role is sent to Tavily, never your resume.

Without a key, or when a search finds too few, the questions come from `interview_bank.json`. It has technical questions for 10 role families, widely asked behavioural and HR questions, and DSA and SQL problems with the approach interviewers expect. To cover a new role, add a family with its own keywords there.

To see the questions for a role without starting a call, run:

```bash
python interview_questions.py "Web Developer"
```

**Where interviews are saved**

Each finished interview, with its results and video, is saved in your browser's own storage (IndexedDB) on your computer. The server keeps nothing about the interview, and the video never leaves your device. **Save video to my computer** puts a `.webm` file in your Downloads folder, and **Download results** saves the feedback as a text file. Clearing your browser's site data, or using a different browser, means the saved interviews aren't there.

## Limits

- It reads PDFs with selectable text. Scanned PDFs need OCR first.
- Jobs come only from the companies in `companies.json`, and skill matching uses the list in `live_jobs.py`.
- AI answers can be wrong. Check every cover letter before you send it.
- A resume belongs to the browser it was uploaded in. There are no user accounts yet.
- Voice answers in the Interview Coach need Chrome or Edge. They use the browser's speech recognition, which in Chrome runs on Google's servers and needs an internet connection. Type your answers if you'd rather not use it.
- Interview questions found on the web are sorted by the AI, so now and then one may be labelled as the wrong kind.

## Where the jobs come from

The agent reads the public job lists of the companies in `companies.json`, through [Greenhouse](https://docs.greenhouse.io/job-board.html), [Lever](https://github.com/lever/postings-api) and [Ashby](https://developers.ashbyhq.com/docs/public-job-posting-api). No API key is needed. The lists are downloaded every 6 hours, and matching happens on the server, so your resume is never sent to these services. Applying happens on the company's own site.

To add a company, find its careers page:

- A link like `boards.greenhouse.io/acme` or `job-boards.greenhouse.io/acme` means `"board": "greenhouse", "slug": "acme"`.
- A link like `jobs.lever.co/acme` means `"board": "lever", "slug": "acme"`.
- A link like `jobs.ashbyhq.com/acme` means `"board": "ashby", "slug": "acme"`.

Then add a line to `companies.json`:

```json
{"name": "Acme", "board": "greenhouse", "slug": "acme", "startup": true}
```

Leave out `"startup": true` if it isn't one. It only adds a Startup label to the job card.

### Optional: more jobs from Adzuna

The agent can also search [the Adzuna API](https://www.adzuna.in), which covers many more companies:

1. Register at [developer.adzuna.com](https://developer.adzuna.com) to get an app ID and key, and put them in `.env`.
2. Run `python live_jobs.py` to check that the key works and what it finds in your country.
3. Restart the app.

Only the role and place you choose are sent to Adzuna, never your resume. Searches are saved for 6 hours to stay within your key's limits, and without a key the app simply uses the companies above.

Before hosting the app for others, read [Adzuna's terms](https://developer.adzuna.com/docs/terms_of_service). Its free tier is meant for evaluating the API, and use that earns money needs a licence.

## Hosting it for other people

By default the server only accepts connections from your own computer. To host it, set `CAREERPILOT_HOST=0.0.0.0`, but first add the following, because resumes are personal data:

- **A server that can run Ollama**, ideally with a GPU. Most simple web hosts can't.
- **HTTPS**, using a reverse proxy such as Caddy or nginx.
- **Rate limits and an upload limit at the proxy.** The agent has no abuse protection of its own, and each chat uses your GPU.
- **A privacy policy.** Uploaded resumes are stored in plain files in `users/` until they are deleted, or for 30 days after a session's last visit.
- **One server process only.** Chats are kept in memory, so they are lost when the server restarts.

### A temporary public link

To show the app to a few people from your own computer, install [Cloudflare Tunnel](https://developers.cloudflare.com/cloudflare-one/connections/connect-apps) with `winget install --id Cloudflare.cloudflared --source winget`, then double-click `start-public.bat`. The link is printed in the tunnel's window as a `trycloudflare.com` address.

This is for demos, not for production. The link changes every time and has no uptime guarantee, and it only works while your computer is on with both windows open. Anyone with the link can use the app and upload a resume, so only share it with people you trust. Close both windows to take it offline.

### A public link that stays the same

A free [ngrok](https://ngrok.com) account includes one fixed address, such as `manzil-ai.ngrok-free.app`. To use it:

1. Sign up at [ngrok.com](https://ngrok.com), then install ngrok with `winget install ngrok.ngrok`.
2. Copy your authtoken from [the dashboard](https://dashboard.ngrok.com/get-started/your-authtoken) and run `ngrok config add-authtoken YOUR_TOKEN` once. Keep the token private.
3. Claim your free domain under [Domains](https://dashboard.ngrok.com/domains), and add it to `.env` as `NGROK_DOMAIN=your-name.ngrok-free.app`.
4. Double-click `start-fixed-link.bat`. The app is live at `https://your-name.ngrok-free.app` every time.

The same limits as above apply: it only works while your computer is on with both windows open, and anyone with the link can use it. On the free plan, visitors see an ngrok notice page once before the app.

## How it's built

`main.py` starts the app. It adds the site's routes from `manzil_site/` in front of the agent's own FastAPI app, which it mounts without changing.

| Path | What it is |
|---|---|
| `main.py` | Starts everything |
| `manzil_site/` | Resource Hub search and its page |
| `step9_web_ui.py`, `web/` | The agent's web app |
| `step5_langgraph.py` | The agent's graph, with memory and human approval |
| `application_letter.py`, `resume_search.py`, `live_jobs.py`, `trained_models.py` | Letters, resume search, job search and the skills model |
| `interview_coach.py` | The Interview Coach's questions, answer checks and report. The browser does the speaking, listening and recording |
| `interview_questions.py`, `interview_bank.json` | Real interview questions from the web for each role, saved for a week, common questions to fall back on, and DSA and SQL problems with the approach interviewers expect |

The agent grew in steps, and these files are working lessons you can read and run. The web app doesn't use them:

| File | What it teaches |
|---|---|
| `tools.py`, `tool_call.py` | Tools and tool calling |
| `agent.py` | An agent is tool calling in a loop |
| `step4_langchain.py` | The same agent with LangChain |
| `step6_finetune.py`, `try_model.py` | Fine-tuning a small model with LoRA. Job Match uses the result. |
| `step7_test_agent.py` | A test paper for the agent |
| `step8_train_gpt.py` | Training a tiny GPT from scratch |

These lessons use the sample jobs in `jobs.json` and a `resume.txt` in the project folder, which isn't included. Create one from your own resume to run them. The questions in `step7_test_agent.py` were written for the author's resume, so change them to match yours.

## License

[MIT](LICENSE)
