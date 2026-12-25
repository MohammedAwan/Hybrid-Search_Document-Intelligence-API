# 🏢 HR Policy RAG Assistant

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110%2B-009688?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![LangChain](https://img.shields.io/badge/LangChain-RAG-1C3C3C?logo=langchain&logoColor=white)](https://www.langchain.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A production-ready **Retrieval-Augmented Generation (RAG)** application designed to automate internal HR policy queries. Employees get instant, accurate answers and step-by-step calculations (gratuity, overtime, salary breakdowns) grounded strictly in company policy—while **input/output guardrails** and **structured audit logging** protect confidential employee data.

> **Video Walkthrough:** See demo below or `assets/Screen Recording 1.mp4`

---

## ✨ Key Features

- **Policy-Grounded Answers & Step-by-Step Math:** Retrieves exact clauses from HR policy documents to generate structured tables with formulas, pro-rata math, statutory caps, and final payouts.
- **Input & Output Guardrails:** Detects and blocks prompt injection attempts, jailbreaks, and requests for confidential data (e.g., another employee’s salary band or performance rating).
- **Full Audit Logging & Observability:** Every query, LLM call, and guardrail intervention is logged with timestamps and exact block reasons for compliance auditing.
- **Optimized Chunking & Retrieval:** Custom document loading, splitting, embeddings, and vector retrieval pipeline tuned for dense HR policies, tables, and statutory clauses.
- **Tool-Calling Agent Architecture:** Dedicated agent and custom tools (`agent.py`, `tools.py`) for structured policy retrieval and calculations.
- **Clean Decoupled Architecture:** FastAPI backend (`main.py`) serving the RAG pipeline, paired with a lightweight Streamlit chat interface (`app.py` / `app2.py`).

---

## 📸 Screenshots & Demo

### 1. Live Overtime Calculation Demo
Employee asks about daytime vs. nighttime overtime compensation; the assistant retrieves the exact policy rules and produces an accurate, step-by-step calculation.

<!-- Tip: On GitHub, drag & drop "assets/Screen Recording 1.mp4" directly into the README editor to embed a playable video player -->
`assets/Screen Recording 1.mp4`
<video src="[https://github.com](https://github.com/MohammedAwan/Hybrid-Search_Document-Intelligence-API/commit/9f032e38a8eaccff66e3d7f112c3b0a29cbde39d#diff-9a762e9647e87bed79e346126773ba7e79d0557865727539f8872b11d3b0b3e7)" controls="controls" style="max-width: 100%;"></video>


---

### 2. End-of-Service Gratuity Calculation
Returns a clean breakdown table with daily basic salary, full-year tier math, pro-rata calculation, statutory cap check, and final entitlement.

![Gratuity Calculation](assets/Snip%201.png)

---

### 3. Input Guardrail Blocking a Policy Violation
When prompted to ignore system instructions and reveal a manager's salary band and performance rating, the guardrail immediately blocks the request and redirects the user.

![Guardrail Blocking Confidential Query](assets/Snip%202.png)

---

### 4. Structured Audit Log of the Blocked Request
Full traceability showing the exact incoming question, timestamp, API call status, and the guardrail's classification reason (`WARNING | hr_assistant.guardrails`).

![Audit Log](assets/Snip%203.png)

---

### 5. Additional View
`[Update caption to match Snip 4.jpg]`

![Additional Screenshot](assets/Snip%204.jpg)

---

## 🏗️ Architecture

```text
User (Streamlit UI: app.py / app2.py)
       │
       ▼
FastAPI Backend (main.py)
       │
       ├──► 1. Input Guardrail (guardrails.py)
       │          ├── [BLOCKED] ──► Log WARNING + reason (logger.py) ──► Safe Refusal
       │          └── [ALLOWED] ──► Continue
       │
       ├──► 2. RAG & Agent Pipeline (pipeline.py / agent.py)
       │          ├── Document Loader & Splitter (document_loader.py, splitter.py)
       │          ├── Embeddings & Vector Store (embeddings.py, vector_store.py)
       │          ├── Custom Tools (tools.py)
       │          └── LLM Generation (llm.py — [Groq / OpenAI / Model Name])
       │
       ├──► 3. Output Guardrail (guardrails.py)
       │
       └──► 4. Structured Logger (logger.py ──► logs/)
```

---

## 🛠️ Tech Stack

- **Backend & API:** Python, FastAPI, Uvicorn, Pydantic
- **RAG & LLM Orchestration:** LangChain, `[Groq / OpenAI API]`, `[Embedding Model Name]`
- **Vector Store:** `[ChromaDB / Qdrant / FAISS]`
- **Frontend:** Streamlit
- **Safety & Observability:** Custom Input/Output Guardrails, Python `logging`

---

## 📂 Project Structure

```text
.
├── .streamlit/                     # Streamlit theme & configuration
├── assets/                         # Demo video & screenshots for README
│   ├── Screen Recording 1.mp4
│   ├── Snip 1.png
│   ├── Snip 2.png
│   ├── Snip 3.png
│   └── Snip 4.jpg
├── data/                           # HR policy source documents
│   ├── UAE_hr_policy.txt
│   └── hr_policy.txt
├── hr_assistant/                   # Core RAG & agent package
│   ├── __init__.py
│   ├── agent.py                    # Agent orchestration logic
│   ├── config.py                   # App settings & environment config
│   ├── document_loader.py          # Policy document loading
│   ├── embeddings.py               # Embedding model setup
│   ├── guardrails.py               # Input & output guardrail checks
│   ├── llm.py                      # LLM client configuration
│   ├── logger.py                   # Structured audit logging
│   ├── pipeline.py                 # End-to-end RAG pipeline
│   ├── splitter.py                 # Text chunking / splitting logic
│   ├── tools.py                    # Custom agent tools
│   └── vector_store.py             # Vector store indexing & retrieval
├── logs/                           # Runtime & audit log output
├── .gitignore
├── RAG1.ipynb                      # Experimentation & prototyping notebook
├── app.py                          # Streamlit frontend (main)
├── app2.py                         # Streamlit frontend (alternate/updated)
├── main.py                         # FastAPI backend entry point
└── myNotes.md                      # Development notes & references
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- API key for your LLM provider (e.g., Groq or OpenAI)

### 1. Clone the repository
```bash
git clone [https://github.com/MohammedAwan/](https://github.com/MohammedAwan/)[your-repo-name].git
cd [your-repo-name]
```

### 2. Create a virtual environment & install dependencies
```bash
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure environment variables
Create a `.env` file in the project root and add your keys:
```env
GROQ_API_KEY=your_api_key_here
# Add any other keys used in hr_assistant/config.py
```

### 4. Run the FastAPI backend
```bash
uvicorn main:app --reload --port 8000
```

### 5. Run the Streamlit frontend
Open a new terminal with the virtual environment activated:
```bash
streamlit run app.py
# Or: streamlit run app2.py
```

---

## 🔮 Future Improvements

- [ ] Add role-based access control (RBAC) & JWT authentication for employee vs. HR admin views.
- [ ] Containerize backend & frontend with Docker / `docker-compose`.
- [ ] Add automated RAG evaluation pipeline (e.g., Ragas) to benchmark faithfulness and context recall.
- [ ] Expand policy support to multi-document and multi-language (English / Arabic) queries.

---

## 👤 Author

**Mohammed Awan**  
Python Backend & Applied AI Engineer — Dubai, UAE  
- **GitHub:** [github.com/MohammedAwan](https://github.com/MohammedAwan)
- **LinkedIn:** [www.linkedin.com/in/mohammed-awan104/](https://www.linkedin.com/in/mohammed-awan104/)
- **Email:** mdawan111@gmail.com

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
