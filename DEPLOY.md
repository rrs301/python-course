# How to run the AI Job Finder

## 1. Services

- In CloudHike, deploy **Postgres** and **AI models**.
- In Browserbase, copy your **API key**.
- These four names go into `.env`: `DATABASE_URL`, `AI_BASE_URL`,
  `AI_API_KEY` and `BROWSERBASE_API_KEY`.

## 2. Setup

1. Clone the code: `git clone <repository address>`
2. Go into the new folder: `cd python-course`
3. Copy `.env.example` to `.env` and fill in your values.
4. Go into the project: `cd projects/5-job-finder`
5. Create and activate a virtual environment.

Windows:

    python -m venv .venv
    .venv\Scripts\Activate.ps1

macOS and Linux:

    python3 -m venv .venv
    source .venv/bin/activate

6. Install the packages: `pip install -r requirements.txt`

## 3. Run

    uvicorn main:app

Open http://localhost:8000

## 4. Not covered: hosting

This guide runs the app on your own computer only. Before public use, it needs
sign-in, because resumes are private, and limits on AI and search use.