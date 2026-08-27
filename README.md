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
- 📄 **Local Document Search (RAG)** — Searches your own PDF files using semantic similarity, not just keyword matching
- 🎯 **Two-Stage Retrieval with Cross-Encoder Reranking** — A bi-encoder transformer retrieves candidate chunks quickly, then a cross-encoder transformer reranks them using joint self-attention across the query and each chunk for higher accuracy
- 🧠 **AI-Powered Synthesis** — Uses Google Gemini to combine and explain findings in natural language
- 📚 **Source Citations** — Every answer includes the sources it was based on (web links + document names) along with relevance scores
- 💬 **Interactive Chat Interface** — Simple command-line conversation loop
- 🧩 **Modular Codebase** — Clean separation of concerns (search, document handling, LLM, agent logic)

---

## Architecture

```
                             ┌─────────────────────┐
                             │      User Query       │
                             └──────────┬────────────┘
                                        │
                     ┌──────────────────┴──────────────────┐
                     ▼                                      ▼
         ┌───────────────────────┐            ┌──────────────────────────────┐
         │   Web Search Module     │            │   Local Document Search (RAG) │
         │   (DuckDuckGo API)       │            └──────────────┬────────────────┘
         └───────────┬─────────────┘                           ▼
                     │                        ┌──────────────────────────────────┐
                     │                        │ Stage 1: Bi-Encoder Retrieval      │
                     │                        │ (SentenceTransformer embeddings +   │
                     │                        │  cosine similarity) → top ~10 chunks│
                     │                        └──────────────┬───────────────────┘
                     │                                       ▼
                     │                        ┌──────────────────────────────────┐
                     │                        │ Stage 2: Cross-Encoder Reranking    │
                     │                        │ (joint self-attention over query +  │
                     │                        │  each chunk) → top 3 best chunks    │
                     │                        └──────────────┬───────────────────┘
                     │                                       │
                     └────────────────┬──────────────────────┘
                                       ▼
                         ┌───────────────────────────┐
                         │   Combined Context Builder   │
                         └──────────────┬─────────────┘
                                        ▼
                         ┌───────────────────────────┐
                         │   Google Gemini AI (LLM)     │
                         └──────────────┬─────────────┘
                                        ▼
                         ┌───────────────────────────┐
                         │  Final Answer + Citations    │
                         └───────────────────────────┘
```

---

## Tech Stack

| Component | Technology |
|-----------|------------|
| Programming Language | Python 3.12 |
| LLM | Google Gemini API (`gemini-3.6-flash`) |
| Web Search | DuckDuckGo Instant Answer API |
| Embeddings (Bi-Encoder, Stage 1 Retrieval) | `sentence-transformers` (`all-MiniLM-L6-v2`) |
| Reranking (Cross-Encoder, Stage 2, Self-Attention) | `sentence-transformers` `CrossEncoder` (`cross-encoder/ms-marco-MiniLM-L-6-v2`) |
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
│   ├── document_store.py       # PDF reading, chunking, bi-encoder embeddings + cross-encoder reranking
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

This project retrieves information from two sources before generation:

1. **Web Retrieval** — Live search results are pulled at query time, so answers can reflect current information.
2. **Document Retrieval (Two-Stage RAG Pipeline)** — Local PDFs go through a more sophisticated two-stage process:

### Stage 1: Bi-Encoder Retrieval (Fast, Approximate)
- PDFs are split into overlapping text chunks
- Each chunk is independently converted into a numerical vector embedding using a transformer (`all-MiniLM-L6-v2`)
- The query is embedded the same way
- **Cosine similarity** ranks all chunks against the query
- The top ~10 candidates are passed to Stage 2

> In a bi-encoder, self-attention happens *within* the query and *within* each chunk separately — the two texts never directly interact during encoding. This makes it very fast but less precise.

### Stage 2: Cross-Encoder Reranking (Slow, Precise)
- Each of the top 10 candidates is paired directly with the query: `(query, chunk)`
- Both are fed **together** into a single transformer (`cross-encoder/ms-marco-MiniLM-L-6-v2`)
- **Self-attention is applied jointly across the query and chunk tokens**, allowing the model to directly evaluate how well the chunk answers the specific query
- This produces a more accurate relevance score, and the top 3 chunks are selected

**Example output from testing** (query: *"What does the document say about AI and climate change?"*):
```
- AI_Climate_Change_Presentation_Notes.pdf (relevance: 1.63)   ← highly relevant
- AI_Climate_Change_Presentation_Notes.pdf (relevance: -0.24)  ← weakly relevant
- AI_Climate_Change_Presentation_Notes.pdf (relevance: -0.52)  ← least relevant
```
The cross-encoder correctly separated the most useful chunk (positive score) from less useful ones (negative scores) — demonstrating that joint self-attention is meaningfully improving retrieval quality rather than passing through raw similarity scores.

### Why Two Stages Instead of One?
Running a cross-encoder over *every* chunk in a large document collection would be too slow, since it processes each query-chunk pair individually through a full transformer. This is the same two-stage retrieve-then-rerank pattern used in real-world search and RAG systems: use a cheap bi-encoder to narrow down candidates, then use an expensive but accurate cross-encoder to pick the best ones.

Both the document context and web search results are combined into a single **context** passed to Gemini alongside the original question, grounding the AI's answer in real, verifiable information instead of relying purely on memorized training data.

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
- Transformer architecture: bi-encoders vs. cross-encoders, and the role of self-attention in each
- Two-stage retrieve-and-rerank pipelines, as used in production search/RAG systems
- Web API integration and data parsing
- Modular Python application design
- Environment and dependency management
- Real-world debugging (virtual environments, deprecated libraries, API versioning)

---

## Author

Built as a GenAI milestone project.

## License

This project is for educational purposes.
