# Postroom — Agentic Email Assistant
Python 3.11 or 3.12 recommended. Local single-user demo; no authentication. Do not expose publicly.

Windows PowerShell:
```
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```
Edit .env with your Groq key, then run:
```
python -m uvicorn app:app --reload
```
Open http://127.0.0.1:8000. First request may download the embedding model. The default embedding dimension is 384; update it if changing embedding models. Email/calendar tools are simulations. Memory is in-process; history is page-session only. No Gmail integration. Model availability depends on your Groq account.
