# Agentic Job Assistant 🤖📄

An **agentic multi-stage AI system** that analyzes resumes and job descriptions, scores fit, and rewrites resumes for ATS optimization — orchestrated with **LangGraph** and powered by **Groq-hosted LLaMA models** behind a FastAPI backend.

This repository focuses on **agentic orchestration, structured extraction, evaluation, and decision-driven routing** rather than UI development.

---

## 🚀 Features

* 📄 Resume & JD ingestion (PDF / DOCX)
* 🧠 Parsing & structured extraction agents
* 📊 Skill-matching & scoring agent
* ✍️ Resume rewriting agent
* 🛑 Deterministic orchestration via LangGraph
* 🌐 FastAPI backend + Swagger UI
* ⚡ Groq-hosted LLaMA inference
* 🧭 Modular agent design

---

## 🧠 Agentic Architecture

```text
Upload Files
     ↓
Parse Resume ── Parse JD
     ↓            ↓
Analyze Resume  Analyze JD
        ↓        ↓
           Match Score
                ↓
        Rewrite Resume Agent
                ↓
           Final Resume
```

---

## 🛠️ Tech Stack

* **Python 3.10+**
* **FastAPI** – API layer
* **LangGraph** – agent orchestration
* **LangChain** – LLM abstraction
* **Groq API** – LLaMA inference
* **PyPDF / python-docx** – document parsing
* **dotenv** – secrets management
* **Uvicorn** – ASGI server

---

## 📁 Project Structure

```text
job-agent/
│
├── app.py
├── schemas.py
├── llm.py
├── .env
│
├── agents/
│     ├── __init__.py
│     ├── resume_parser.py
│     ├── jd_parser.py
│     ├── resume_analyzer.py
│     ├── jd_analyzer.py
│     ├── matching_agent.py
│     ├── rewrite_agent.py
│
└── workflows/
      ├── __init__.py
      └── job_application_graph.py
```

---

## ⚙️ Setup Instructions

### 1️⃣ Create Environment

```bash
conda create -n job-agent python=3.10
conda activate job-agent
```

---

### 2️⃣ Install Dependencies

```bash
pip install fastapi uvicorn langgraph langchain langchain-community langchain-groq python-dotenv pydantic pypdf python-docx
```

---

### 3️⃣ Configure Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_key_here
```

---

### 4️⃣ Run the Server

```bash
uvicorn app:app --reload
```

Open:

👉 [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 🧪 Using the API

1. Open Swagger UI
2. Call `/apply`
3. Upload resume + JD
4. Receive:

```json
{
  "match_score": 78,
  "final_resume": "...",
  "rewritten": true
}
```

---

## 💡 Why This Project Matters

This repo demonstrates:

* ✔️ multi-agent AI design
* ✔️ document intelligence pipelines
* ✔️ conditional orchestration
* ✔️ structured extraction
* ✔️ production-style backend design

Great for showcasing skills in:

> Agentic AI • LLM Systems • Applied GenAI • Backend Orchestration

---

## 🛣️ Roadmap

* [ ] Evaluator / critic agents
* [ ] Self-improving loops
* [ ] Cover-letter agent
* [ ] Vector memory (FAISS / Chroma)
* [ ] Resume diff output
* [ ] PDF export
* [ ] UI dashboard
* [ ] Job scraping agent
* [ ] Telemetry & scoring history

---

## 📜 License

MIT License — free to use and extend.

---

## 🙌 Acknowledgements

* LangGraph
* Groq
* Meta LLaMA
* FastAPI

---

If this repo helped you, ⭐ star it and share feedback!
