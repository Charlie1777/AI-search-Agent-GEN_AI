# 🚀 AI Research Agent Project - Complete Guide

## Project Overview

### Project Name
**"Intelligent Multi-Source Research Agent with Retrieval Augmented Generation (RAG)"**

### What is this project?
An AI-powered system that takes complex research queries and automatically:
- Searches multiple sources (web, documents, APIs)
- Extracts relevant information
- Analyzes and synthesizes data
- Provides comprehensive, cited answers
- Learns from document context to improve responses

---

## 📋 Project Details

### Core Concept
Build a sophisticated research agent that acts like a personal research assistant. Instead of manually searching Google, reading documents, and compiling info, users ask one question and get AI-synthesized answers from multiple sources.

### Example Use Cases:
1. **Student Research**: "Explain quantum computing and find the latest research papers"
2. **Business Intelligence**: "What are the current trends in AI in healthcare industry?"
3. **Content Creation**: "Find information about XYZ topic and create an outline"
4. **Competitive Analysis**: "Compare top 3 AI companies' latest announcements"
5. **Learning**: "Teach me Python decorators with real-world examples"

### Key Features
1. **Multi-Source Integration**
   - Web search (DuckDuckGo/Google API)
   - Local document processing (PDF, TXT, MD)
   - Wikipedia integration
   - Custom knowledge bases

2. **RAG (Retrieval Augmented Generation)**
   - Vector embeddings for semantic search
   - Document chunking & indexing
   - Context-aware responses

3. **AI Agent Architecture**
   - Intelligent query understanding
   - Source selection & aggregation
   - Response synthesis with citations
   - Conversation memory

4. **User Interface**
   - CLI interface (Phase 1)
   - Web API with FastAPI (Phase 2)
   - Interactive chat interface (Phase 3)

---

## 🎯 Why Build This Project?

### Learning Outcomes
- ✅ Master LLM API integration (Claude/OpenAI)
- ✅ Understand RAG architecture & vector databases
- ✅ Build production-ready Python applications
- ✅ Work with multiple data sources & APIs
- ✅ Design multi-agent systems
- ✅ Learn prompt engineering at scale
- ✅ Implement semantic search & embeddings

### Career & Portfolio Value
- 🏆 Stands out to employers - not a basic chatbot
- 📁 Demonstrates full-stack AI capabilities
- 🔧 Shows real-world problem-solving skills
- 📊 Showcases system design ability
- 🌐 Portfolio project with production potential

### Industry Relevance
- RAG is the #1 technique for enterprise GenAI
- Multi-agent systems are the future of AI
- Companies need research automation tools
- Competitive advantage for job applications

---

## 📦 What You Need

### Technical Requirements

#### 1. **Programming Skills**
- Python (intermediate level - you have this!)
- OOP concepts
- API integration
- Basic async/await

#### 2. **Python Libraries**
```
Core AI:
- anthropic (Claude API)
- openai (Optional - GPT integration)
- langchain (LLM orchestration)

Data Processing:
- pandas (data manipulation)
- numpy (numerical operations)

Vector & Embeddings:
- sentence-transformers (embeddings)
- faiss (vector search)
- chromadb (vector database)

Web & APIs:
- requests (HTTP requests)
- fastapi (web framework)
- uvicorn (ASGI server)
- BeautifulSoup4 (web scraping)

Document Processing:
- pypdf (PDF handling)
- python-docx (Word docs)

Utilities:
- python-dotenv (environment variables)
- loguru (logging)
```

#### 3. **External APIs & Services**
- **Claude API** (Anthropic) - Primary LLM [Free tier available]
- **DuckDuckGo API** or **SerpAPI** - Web search
- **HuggingFace** - Embeddings (free, self-hosted)
- **Optional**: OpenAI API, Google Search API

#### 4. **Hardware**
- 8GB RAM minimum (16GB recommended)
- 10GB disk space
- GPU optional (for local embeddings)

#### 5. **Development Tools**
- VS Code or PyCharm
- Git & GitHub
- Conda/Venv (Python virtual environment)
- Postman (API testing)
- Docker (optional, for deployment)

---

## 🛠️ Complete Setup Process

### Phase 1: Environment Setup

#### Step 1: Create Project Directory
```bash
# Create project folder
mkdir ai-research-agent
cd ai-research-agent

# Initialize Git
git init
echo "# AI Research Agent" > README.md
```

#### Step 2: Setup Python Virtual Environment
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip
```

#### Step 3: Install Required Dependencies
```bash
# Create requirements.txt file first
cat > requirements.txt << EOF
# Core AI Libraries
anthropic>=0.7.0
langchain>=0.1.0
langchain-community>=0.0.10

# Data Processing
pandas>=2.0.0
numpy>=1.24.0

# Vector & Search
sentence-transformers>=2.2.0
faiss-cpu>=1.7.0
chromadb>=0.4.0

# Web & APIs
requests>=2.31.0
fastapi>=0.104.0
uvicorn>=0.24.0
beautifulsoup4>=4.12.0

# Document Processing
pypdf>=3.17.0
python-docx>=0.8.11

# Utilities
python-dotenv>=1.0.0
loguru>=0.7.0
pydantic>=2.0.0
EOF

# Install all dependencies
pip install -r requirements.txt
```

#### Step 4: Setup Environment Variables
```bash
# Create .env file
cat > .env << EOF
# API Keys
ANTHROPIC_API_KEY=your_claude_api_key_here
OPENAI_API_KEY=your_openai_key_here (optional)
SERP_API_KEY=your_serp_api_key_here (optional)

# Configuration
LLM_MODEL=claude-3-5-sonnet-20241022
EMBEDDING_MODEL=all-MiniLM-L6-v2
VECTOR_DB_PATH=./data/vectors
DOCUMENTS_PATH=./data/documents
LOG_LEVEL=INFO
EOF

# Create .gitignore
cat > .gitignore << EOF
.env
venv/
__pycache__/
*.pyc
.DS_Store
data/vectors/
*.db
.vscode/
.idea/
logs/
EOF
```

#### Step 5: Get API Keys
```
1. Claude API Key:
   - Go to https://console.anthropic.com
   - Sign up/Login
   - Create API key
   - Copy to .env file

2. (Optional) SerpAPI for Web Search:
   - Go to https://serpapi.com
   - Free tier: 100 searches/month
   - Get API key

3. (Optional) OpenAI Key:
   - Go to https://platform.openai.com
   - Create API key
```

---

### Phase 2: Project Structure Setup

#### Create Directory Structure
```bash
mkdir -p {src,data,tests,logs,config}
mkdir -p data/{documents,vectors}

# Create project structure files
touch src/__init__.py
touch src/agent.py
touch src/embeddings.py
touch src/search.py
touch src/llm.py
touch src/utils.py
touch tests/__init__.py
touch tests/test_agent.py
touch config/config.py
```

#### Project Structure Overview
```
ai-research-agent/
├── src/
│   ├── __init__.py
│   ├── agent.py           # Main agent logic
│   ├── embeddings.py      # Embedding generation
│   ├── search.py          # Search integrations
│   ├── llm.py            # LLM interactions
│   ├── retriever.py       # RAG retriever
│   └── utils.py          # Utility functions
├── data/
│   ├── documents/         # User documents
│   └── vectors/          # Vector DB
├── config/
│   └── config.py         # Configuration
├── tests/
│   └── test_agent.py
├── .env                  # Environment variables
├── .gitignore
├── requirements.txt
└── main.py              # Entry point
```

---

## 💻 How to Build This Project

### Step 1: Create Core Configuration
**File: `config/config.py`**

```python
import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

class Config:
    # API Configuration
    ANTHROPIC_API_KEY = os.getenv('ANTHROPIC_API_KEY')
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')
    
    # Model Configuration
    LLM_MODEL = os.getenv('LLM_MODEL', 'claude-3-5-sonnet-20241022')
    EMBEDDING_MODEL = os.getenv('EMBEDDING_MODEL', 'all-MiniLM-L6-v2')
    
    # Paths
    VECTOR_DB_PATH = Path(os.getenv('VECTOR_DB_PATH', './data/vectors'))
    DOCUMENTS_PATH = Path(os.getenv('DOCUMENTS_PATH', './data/documents'))
    
    # Ensure directories exist
    VECTOR_DB_PATH.mkdir(parents=True, exist_ok=True)
    DOCUMENTS_PATH.mkdir(parents=True, exist_ok=True)
```

### Step 2: Create Embedding Module
**File: `src/embeddings.py`**

```python
from sentence_transformers import SentenceTransformer
from loguru import logger
import numpy as np

class EmbeddingEngine:
    def __init__(self, model_name='all-MiniLM-L6-v2'):
        """Initialize embedding model"""
        logger.info(f"Loading embedding model: {model_name}")
        self.model = SentenceTransformer(model_name)
        
    def embed_text(self, text):
        """Convert text to embedding"""
        return self.model.encode(text, convert_to_numpy=True)
    
    def embed_texts(self, texts):
        """Convert multiple texts to embeddings"""
        return self.model.encode(texts, convert_to_numpy=True)
    
    def similarity(self, text1, text2):
        """Calculate similarity between two texts"""
        emb1 = self.embed_text(text1)
        emb2 = self.embed_text(text2)
        return np.dot(emb1, emb2) / (np.linalg.norm(emb1) * np.linalg.norm(emb2))
```

### Step 3: Create Search Module
**File: `src/search.py`**

```python
import requests
from typing import List
from loguru import logger

class WebSearcher:
    def __init__(self, api_key=None):
        """Initialize web searcher"""
        self.api_key = api_key
        
    def search_duckduckgo(self, query: str, num_results=5):
        """Search using DuckDuckGo (free, no key needed)"""
        try:
            url = "https://api.duckduckgo.com/"
            params = {
                'q': query,
                'format': 'json',
                'max_results': num_results
            }
            response = requests.get(url, params=params, timeout=10)
            data = response.json()
            
            results = []
            for item in data.get('Results', [])[:num_results]:
                results.append({
                    'title': item.get('Title', ''),
                    'url': item.get('FirstURL', ''),
                    'snippet': item.get('Text', '')
                })
            return results
        except Exception as e:
            logger.error(f"Search error: {e}")
            return []
    
    def search_serp_api(self, query: str, num_results=5):
        """Search using SerpAPI (requires key)"""
        if not self.api_key:
            logger.warning("SerpAPI key not provided")
            return []
        
        try:
            from serpapi import GoogleSearch
            params = {
                "q": query,
                "api_key": self.api_key,
                "num": num_results
            }
            search = GoogleSearch(params)
            results = search.get_dict()
            
            web_results = []
            for item in results.get('organic_results', [])[:num_results]:
                web_results.append({
                    'title': item.get('title', ''),
                    'url': item.get('link', ''),
                    'snippet': item.get('snippet', '')
                })
            return web_results
        except Exception as e:
            logger.error(f"SerpAPI error: {e}")
            return []
```

### Step 4: Create LLM Module
**File: `src/llm.py`**

```python
from anthropic import Anthropic
from loguru import logger

class LLMInterface:
    def __init__(self, api_key, model='claude-3-5-sonnet-20241022'):
        """Initialize Claude LLM"""
        self.client = Anthropic(api_key=api_key)
        self.model = model
        self.conversation_history = []
        
    def ask(self, prompt: str, context: str = "") -> str:
        """Ask LLM a question with optional context"""
        full_prompt = f"{context}\n\nQuestion: {prompt}" if context else prompt
        
        self.conversation_history.append({
            "role": "user",
            "content": full_prompt
        })
        
        try:
            response = self.client.messages.create(
                model=self.model,
                max_tokens=2048,
                messages=self.conversation_history
            )
            
            answer = response.content[0].text
            self.conversation_history.append({
                "role": "assistant",
                "content": answer
            })
            
            return answer
        except Exception as e:
            logger.error(f"LLM error: {e}")
            return f"Error: {str(e)}"
    
    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []
```

### Step 5: Create Main Agent
**File: `src/agent.py`**

```python
from typing import List, Dict
from loguru import logger
from .search import WebSearcher
from .llm import LLMInterface
from .embeddings import EmbeddingEngine

class ResearchAgent:
    def __init__(self, api_key, serp_api_key=None):
        """Initialize research agent"""
        self.llm = LLMInterface(api_key=api_key)
        self.searcher = WebSearcher(api_key=serp_api_key)
        self.embeddings = EmbeddingEngine()
        self.search_results = []
        
    def search_and_synthesize(self, query: str, num_sources=5):
        """Main function: search and synthesize answer"""
        logger.info(f"Processing query: {query}")
        
        # Step 1: Search
        self.search_results = self.searcher.search_duckduckgo(query, num_sources)
        logger.info(f"Found {len(self.search_results)} results")
        
        # Step 2: Format context
        context = self._format_context(query)
        
        # Step 3: Generate answer with LLM
        answer = self.llm.ask(query, context=context)
        
        return {
            'query': query,
            'answer': answer,
            'sources': self.search_results
        }
    
    def _format_context(self, query: str) -> str:
        """Format search results as context"""
        context = f"Based on search results for '{query}':\n\n"
        
        for i, result in enumerate(self.search_results, 1):
            context += f"{i}. {result['title']}\n"
            context += f"   Source: {result['url']}\n"
            context += f"   {result['snippet']}\n\n"
        
        return context
    
    def interactive_chat(self):
        """Start interactive chat mode"""
        print("\n🤖 AI Research Agent - Interactive Mode")
        print("Type 'quit' to exit\n")
        
        while True:
            query = input("You: ").strip()
            
            if query.lower() == 'quit':
                print("Goodbye!")
                break
            
            result = self.search_and_synthesize(query)
            print(f"\n🤖 Agent: {result['answer']}\n")
            print("📚 Sources:")
            for source in result['sources']:
                print(f"  - {source['title']}")
                print(f"    {source['url']}\n")
```

### Step 6: Create Main Entry Point
**File: `main.py`**

```python
from config.config import Config
from src.agent import ResearchAgent
from loguru import logger
import sys

# Setup logging
logger.add("logs/agent.log", rotation="500 MB")

def main():
    """Main entry point"""
    logger.info("Starting AI Research Agent")
    
    # Initialize agent
    agent = ResearchAgent(
        api_key=Config.ANTHROPIC_API_KEY,
        serp_api_key=Config.OPENAI_API_KEY  # Or your SerpAPI key
    )
    
    # Start interactive mode
    agent.interactive_chat()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nShutting down...")
        logger.info("Agent shut down")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        sys.exit(1)
```

### Step 7: Test the Setup
```bash
# Run the agent
python main.py

# Try a query:
# You: What are the latest advancements in AI in 2024?
```

---

## 🚀 Advanced Features (Phase 2+)

### Feature 1: Document Processing & RAG
- Upload PDF/TXT files
- Create vector embeddings
- Store in vector database
- Retrieve relevant chunks for context

### Feature 2: Web API
```bash
# Use FastAPI to expose as REST API
# POST /search
# GET /history
# DELETE /clear
```

### Feature 3: Multi-turn Conversation
- Maintain conversation context
- Remember previous queries
- Follow-up question handling

### Feature 4: Source Citation
- Track which source each fact came from
- Generate bibliography
- Quote verification

### Feature 5: Custom Knowledge Base
- Allow users to upload custom documents
- Create private knowledge bases
- Personalized research

---

## 📊 Project Milestones

### Week 1-2: Setup & Core
- ✅ Environment setup
- ✅ API integration
- ✅ Basic search functionality
- ✅ LLM integration

### Week 3-4: Enhancement
- ✅ RAG implementation
- ✅ Vector database
- ✅ Document processing
- ✅ Interactive CLI

### Week 5-6: Production
- ✅ Web API (FastAPI)
- ✅ Error handling
- ✅ Logging & monitoring
- ✅ Testing

### Week 7-8: Deployment
- ✅ Docker containerization
- ✅ Cloud deployment (Heroku/AWS)
- ✅ Documentation
- ✅ Portfolio presentation

---

## 🐛 Troubleshooting

### Common Issues

**Issue 1: "ModuleNotFoundError"**
```bash
# Solution: Ensure virtual environment is active
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows
pip install -r requirements.txt
```

**Issue 2: "API Key Invalid"**
```bash
# Solution: Verify .env file
cat .env
# Ensure key is correctly copied from Anthropic console
```

**Issue 3: "No module named 'sentence_transformers'"**
```bash
# Solution: Install missing dependency
pip install sentence-transformers
```

**Issue 4: "Connection timeout"**
```bash
# Solution: Check internet and API rate limits
# Add retry logic in src/search.py
```

---

## 📚 Learning Resources

### Recommended Reading
1. **RAG Concepts**: https://www.deeplearning.ai/short-courses/rag-systems/
2. **LangChain Docs**: https://python.langchain.com/
3. **Claude API Guide**: https://docs.anthropic.com/
4. **Vector Databases**: https://www.pinecone.io/learn/

### YouTube Tutorials
- Langchain + Claude Integration
- Building RAG Systems
- FastAPI + LLM APIs

---

## 🎯 Next Steps After Completion

1. **Deploy**: Use Docker + Heroku/AWS
2. **Enhance**: Add more data sources
3. **Scale**: Implement caching, optimization
4. **Monetize**: Create SaaS version
5. **Share**: Open source on GitHub

---

## 📞 Quick Reference

### Essential Commands
```bash
# Activate environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run project
python main.py

# Run tests
pytest tests/

# Check logs
tail -f logs/agent.log

# Deactivate environment
deactivate
```

---

**Good luck! This project will significantly boost your GenAI skills and portfolio! 🚀**
