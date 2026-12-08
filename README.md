# Agentic AI Email Assistant

An intelligent email assistant built with **LangGraph, Groq, and LangMem**. It automatically classifies incoming emails, generates appropriate responses, executes tools, and remembers relevant contact information and preferences using semantic memory.

The project combines a structured email triage workflow with a ReAct agent and a modern web dashboard powered by FastAPI.

## Features

- **Email Triage:** Classifies emails into `IGNORE`, `NOTIFY`, or `RESPOND`.
- **Agentic Workflow:** Routes emails to a ReAct agent when a response or action is required.
- **Tool Calling:** Simulates email sending, calendar availability checks, and meeting scheduling.
- **Semantic Memory:** Stores and retrieves contact details and preferences using LangMem.
- **Web Dashboard:** Displays classifications, explanations, generated responses, tool activity, and analysis history.

## Workflow

```mermaid
flowchart TD
    A[Incoming Email] --> B[Triage Router]
    B -->|Ignore| C[End]
    B -->|Notify| C
    B -->|Respond| D[ReAct Agent]
    D <--> E[Email and Calendar Tools]
    D <--> F[Semantic Memory]
    D --> G[Final Response]
```

## Tech Stack

- Python, LangGraph, LangChain, LangMem
- Groq LLM API
- Hugging Face Embeddings and Sentence Transformers
- FastAPI and Uvicorn
- HTML, CSS, and JavaScript

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/mohamedhazem889/Agentic-AI-Email-Assistant.git
cd Agentic-AI-Email-Assistant
```

### 2. Create and activate a virtual environment

Python 3.12 is recommended. Run the following commands in Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

```powershell
Copy-Item .env.example .env
```

Add your [Groq API key](https://console.groq.com/keys) to the `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
TRIAGE_MODEL=openai/gpt-oss-20b
RESPONSE_MODEL=openai/gpt-oss-120b
```

Never commit your real API key to GitHub.

### 5. Run the application

```bash
python -m uvicorn app:app --reload
```

- Web dashboard: http://127.0.0.1:8000
- API documentation: http://127.0.0.1:8000/docs

Enter an email's sender, recipient, subject, and body in the dashboard, then submit it for analysis. The first request may take longer while the embedding model downloads.

## Current Limitations

Email and calendar tools are simulated, not connected to Gmail or Google Calendar. Semantic memory uses an in-memory store and is reset when the server restarts. The application is intended for local demonstration and does not include authentication.
