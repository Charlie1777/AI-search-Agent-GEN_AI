# 🤖 AI Research Agent with RAG

An AI-powered research assistant that answers questions by combining **real-time web search** and **your own local documents (PDFs)**, then uses Google's Gemini AI to synthesize a clear, cited answer.

---

## 📋 Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Setup Instructions](#setup-instructions)
- [Usage](#usage)
- [Example](#example)
- [How It Works (RAG Explained)](#how-it-works-rag-explained)
- [Future Improvements](#future-improvements)
- [Learning Outcomes](#learning-outcomes)

---

## Overview

Instead of manually Googling a question and reading through multiple sources, this agent does it for you:

1. You ask a question
2. It searches the web **and** your local PDF documents
3. It sends the relevant information to Gemini AI
4. Gemini synthesizes everything into one clear, well-structured answer
5. It shows you exactly which sources (web links and/or documents) the answer came from

This project demonstrates a core Generative AI technique called **RAG (Retrieval Augmented Generation)** — instead of relying only on what the AI model was trained on, we *retrieve* fresh, relevant information first and feed it to the model as context before it generates an answer.

---

## Features

- 🔍 **Web Search Integration** — Fetches live results from DuckDuckGo
- 📄 **Local Document Search (RAG)** — Searches your own PDF files using semantic similarity (not just keyword matching)
- 🧠 **AI-Powered Synthesis** — Uses Google Gemini to combine and explain findings in natural language
- 📚 **Source Citations** — Every answer includes the sources it was based on (web links + document names)
- 💬 **Interactive Chat Interface** — Simple command-line conversation loop
- 🧩 **Modular Codebase** — Clean separation of concerns (search, document handling, LLM, agent logic)

---

## Architecture

```
                         ┌─────────────────────┐
                         │      User Query      │
                         └──────────┬───────────┘
                                    │
                 ┌──────────────────┴──────────────────┐
                 ▼                                      ▼
     ┌───────────────────────┐            ┌──────────────────────────┐
     │   Web Search Module    │            │  Local Document Search    │
     │   (DuckDuckGo API)      │            │  (PDF + Embeddings/RAG)   │
     └───────────┬────────────┘            └────────────┬──────────────┘
                 │                                       │
                 └────────────────┬──────────────────────┘
                                   ▼
                     ┌───────────────────────────┐
                     │   Combined Context Builder  │
                     └──────────────┬─────────────┘
                                    ▼
                     ┌───────────────────────────┐
                     │   Google Gemini AI (LLM)    │
                     └──────────────┬─────────────┘
                                    ▼
                     ┌───────────────────────────┐
                     │  Final Answer + Citations   │
                     └───────────────────────────┘
```

---

## Tech Stack

| Component | Technology |
|-----------|------------|
| Programming Language | Python 3.12 |
| LLM | Google Gemini API (`gemini-3.6-flash`) |
| Web Search | DuckDuckGo Instant Answer API |
| Embeddings (for RAG) | `sentence-transformers` (`all-MiniLM-L6-v2`) |
| PDF Processing | `pypdf` |
| Environment Management | `python-dotenv`, `venv` |
| Logging | `loguru` |
| IDE | PyCharm Community Edition |

---

## Project Structure

```
ai-research-agent/
├── .venv/                     # Virtual environment (not committed)
├── documents/                 # Place your PDF files here for document search
├── src/
│   ├── __init__.py
│   ├── search.py               # Web search logic (DuckDuckGo)
│   ├── llm.py                  # Gemini AI interface
│   ├── document_store.py       # PDF reading, chunking, embeddings, semantic search
│   └── agent.py                # Core agent logic combining search + documents + LLM
├── main.py                    # Entry point — run this to start the agent
├── requirements.txt            # Python dependencies
├── .env                        # API keys (not committed — see Setup)
├── .gitignore
└── README.md                   # This file
```

---

## Setup Instructions

### 1. Prerequisites
- Python 3.10+
- A free Google Gemini API key ([get one here](https://aistudio.google.com/apikey))

### 2. Clone / Download the Project
```bash
cd path/to/your/projects
# place project folder here
```

### 3. Create and Activate a Virtual Environment
```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# Mac/Linux
source .venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Configure API Key
Create a `.env` file in the project root:
```
GEMINI_API_KEY=your_gemini_api_key_here
```

### 6. (Optional) Add Documents for RAG
Place any PDF files you want the agent to search inside the `documents/` folder.

### 7. Run the Agent
```bash
python main.py
```

---

## Usage

Once running, simply type your question:

```
🤖 AI Research Agent - Interactive Mode
Type 'quit' to exit

You: What is machine learning?
```

The agent will:
1. Search your local documents (if any are relevant)
2. Search the web
3. Generate a synthesized answer
4. List all sources used

Type `quit` at any time to exit.

---

## Example

**Input:**
```
You: what is machine learning?
```

**Output:**
```
🤖 Agent: Machine learning is a subfield of artificial intelligence within
computer science that focuses on developing statistical algorithms that can
learn from data and generalize to unseen data, allowing systems to perform
tasks without being explicitly programmed...

🌐 From web:
  - Machine learning
    https://en.wikipedia.org/wiki/Machine_learning
  - Deep learning — branch of ML concerned with artificial neural networks
    https://duckduckgo.com/Deep_learning
```

---

## How It Works (RAG Explained)

**RAG (Retrieval Augmented Generation)** solves a key limitation of LLMs: they only know what they were trained on, and that knowledge can be outdated or incomplete.

This project implements RAG in two parallel retrieval steps:

1. **Web Retrieval** — Live search results are pulled at query time, so answers can reflect current information.
2. **Document Retrieval** — Local PDFs are:
   - Split into overlapping text chunks
   - Converted into numerical vector embeddings using `sentence-transformers`
   - Compared against the embedded query using **cosine similarity**
   - The most relevant chunks are retrieved

Both retrieved sets of information are combined into a single **context** that is passed to Gemini alongside the original question. This grounds the AI's answer in real, verifiable information instead of relying purely on memorized training data.

---

## Future Improvements

- [ ] Persistent vector database (e.g., ChromaDB) instead of in-memory embeddings
- [ ] Support for more file types (Word docs, TXT, Markdown)
- [ ] Web-based UI using FastAPI + simple frontend
- [ ] Multi-turn conversation memory
- [ ] Better source ranking and deduplication
- [ ] Support for multiple LLM providers (fallback if one is down)

---

## Learning Outcomes

Through building this project, the following concepts and skills were applied:

- LLM API integration and prompt engineering
- Retrieval Augmented Generation (RAG) architecture
- Vector embeddings and semantic similarity search
- Web API integration and data parsing
- Modular Python application design
- Environment and dependency management
- Real-world debugging (virtual environments, deprecated libraries, API versioning)

---

## Author

Built as a GenAI milestone project.

## License

This project is for educational purposes.
