# ⚡ Quick Start Checklist - AI Research Agent

## Pre-Setup Checklist (5 minutes)

- [ ] Python 3.8+ installed? Check: `python --version`
- [ ] Git installed? Check: `git --version`
- [ ] VS Code or IDE ready
- [ ] Internet connection working
- [ ] Create GitHub account (optional but recommended)

---

## API Key Setup Checklist (10 minutes)

### 1. Claude API Key (REQUIRED)
- [ ] Go to https://console.anthropic.com
- [ ] Sign up or login
- [ ] Click "Create API Key"
- [ ] Copy the key
- [ ] Save in `.env` file as: `ANTHROPIC_API_KEY=your_key_here`

### 2. SerpAPI Key (OPTIONAL - for better web search)
- [ ] Go to https://serpapi.com
- [ ] Sign up (free tier: 100 searches/month)
- [ ] Get API key
- [ ] Add to `.env` as: `SERP_API_KEY=your_key_here`

### 3. Verify Keys
- [ ] `.env` file created
- [ ] `.env` added to `.gitignore`
- [ ] Keys are valid (test with curl or Python)

---

## Installation Checklist (15 minutes)

### Step 1: Clone/Create Project
```bash
mkdir ai-research-agent
cd ai-research-agent
git init
```
- [ ] Completed

### Step 2: Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux
# OR
venv\Scripts\activate     # Windows
```
- [ ] Virtual environment active (you should see `(venv)` in terminal)

### Step 3: Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```
Copy this into `requirements.txt` and save:
```
anthropic>=0.7.0
langchain>=0.1.0
langchain-community>=0.0.10
pandas>=2.0.0
numpy>=1.24.0
sentence-transformers>=2.2.0
faiss-cpu>=1.7.0
chromadb>=0.4.0
requests>=2.31.0
fastapi>=0.104.0
uvicorn>=0.24.0
beautifulsoup4>=4.12.0
pypdf>=3.17.0
python-docx>=0.8.11
python-dotenv>=1.0.0
loguru>=0.7.0
pydantic>=2.0.0
```
- [ ] All packages installed successfully
- [ ] Run: `pip list` to verify

### Step 4: Create Project Structure
```bash
mkdir -p src config data/documents data/vectors tests logs
touch src/__init__.py config/config.py src/agent.py src/llm.py src/search.py src/embeddings.py main.py
```
- [ ] All folders created
- [ ] All files created

### Step 5: Create Environment File
Create `.env` file:
```
ANTHROPIC_API_KEY=your_claude_key_here
OPENAI_API_KEY=your_serp_api_key_here
LLM_MODEL=claude-3-5-sonnet-20241022
EMBEDDING_MODEL=all-MiniLM-L6-v2
VECTOR_DB_PATH=./data/vectors
DOCUMENTS_PATH=./data/documents
LOG_LEVEL=INFO
```
- [ ] `.env` file created with keys
- [ ] `.env` is in `.gitignore`

### Step 6: Create .gitignore
```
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
*.log
```
- [ ] `.gitignore` created

---

## Code Setup Checklist (20 minutes)

Copy these files into your project:

### File 1: `config/config.py`
```python
import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

class Config:
    ANTHROPIC_API_KEY = os.getenv('ANTHROPIC_API_KEY')
    OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')
    LLM_MODEL = os.getenv('LLM_MODEL', 'claude-3-5-sonnet-20241022')
    EMBEDDING_MODEL = os.getenv('EMBEDDING_MODEL', 'all-MiniLM-L6-v2')
    VECTOR_DB_PATH = Path(os.getenv('VECTOR_DB_PATH', './data/vectors'))
    DOCUMENTS_PATH = Path(os.getenv('DOCUMENTS_PATH', './data/documents'))
    
    VECTOR_DB_PATH.mkdir(parents=True, exist_ok=True)
    DOCUMENTS_PATH.mkdir(parents=True, exist_ok=True)
```
- [ ] File created and saved

### File 2: `src/embeddings.py`
```python
from sentence_transformers import SentenceTransformer
from loguru import logger
import numpy as np

class EmbeddingEngine:
    def __init__(self, model_name='all-MiniLM-L6-v2'):
        logger.info(f"Loading embedding model: {model_name}")
        self.model = SentenceTransformer(model_name)
        
    def embed_text(self, text):
        return self.model.encode(text, convert_to_numpy=True)
    
    def embed_texts(self, texts):
        return self.model.encode(texts, convert_to_numpy=True)
```
- [ ] File created

### File 3: `src/search.py`
```python
import requests
from typing import List
from loguru import logger

class WebSearcher:
    def __init__(self, api_key=None):
        self.api_key = api_key
        
    def search_duckduckgo(self, query: str, num_results=5):
        try:
            url = "https://api.duckduckgo.com/"
            params = {'q': query, 'format': 'json', 'max_results': num_results}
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
```
- [ ] File created

### File 4: `src/llm.py`
```python
from anthropic import Anthropic
from loguru import logger

class LLMInterface:
    def __init__(self, api_key, model='claude-3-5-sonnet-20241022'):
        self.client = Anthropic(api_key=api_key)
        self.model = model
        self.conversation_history = []
        
    def ask(self, prompt: str, context: str = "") -> str:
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
```
- [ ] File created

### File 5: `src/agent.py`
```python
from typing import List, Dict
from loguru import logger
from .search import WebSearcher
from .llm import LLMInterface
from .embeddings import EmbeddingEngine

class ResearchAgent:
    def __init__(self, api_key, serp_api_key=None):
        self.llm = LLMInterface(api_key=api_key)
        self.searcher = WebSearcher(api_key=serp_api_key)
        self.embeddings = EmbeddingEngine()
        self.search_results = []
        
    def search_and_synthesize(self, query: str, num_sources=5):
        logger.info(f"Processing query: {query}")
        
        self.search_results = self.searcher.search_duckduckgo(query, num_sources)
        logger.info(f"Found {len(self.search_results)} results")
        
        context = self._format_context(query)
        answer = self.llm.ask(query, context=context)
        
        return {
            'query': query,
            'answer': answer,
            'sources': self.search_results
        }
    
    def _format_context(self, query: str) -> str:
        context = f"Based on search results for '{query}':\n\n"
        
        for i, result in enumerate(self.search_results, 1):
            context += f"{i}. {result['title']}\n"
            context += f"   Source: {result['url']}\n"
            context += f"   {result['snippet']}\n\n"
        
        return context
    
    def interactive_chat(self):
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
- [ ] File created

### File 6: `main.py`
```python
from config.config import Config
from src.agent import ResearchAgent
from loguru import logger
import sys

logger.add("logs/agent.log", rotation="500 MB")

def main():
    logger.info("Starting AI Research Agent")
    
    agent = ResearchAgent(
        api_key=Config.ANTHROPIC_API_KEY,
        serp_api_key=Config.OPENAI_API_KEY
    )
    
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
- [ ] File created

---

## Testing Checklist (5 minutes)

### Test 1: Verify Installation
```bash
python -c "import anthropic; print('Anthropic SDK installed')"
python -c "from sentence_transformers import SentenceTransformer; print('Transformers installed')"
```
- [ ] Both commands output successfully

### Test 2: Verify API Key
```bash
python -c "from config.config import Config; print('API Key loaded!' if Config.ANTHROPIC_API_KEY else 'No API key')"
```
- [ ] Output shows "API Key loaded!"

### Test 3: Run Agent
```bash
python main.py
```

Try a simple query:
```
You: What is machine learning?
```

- [ ] Agent responds
- [ ] Sources are listed
- [ ] No errors in logs

---

## Troubleshooting Quick Fix

| Problem | Solution |
|---------|----------|
| `ModuleNotFoundError` | Run: `pip install -r requirements.txt` |
| `API Key error` | Check `.env` file, verify key copied correctly |
| `Connection error` | Check internet, verify API is not rate limited |
| `Import errors` | Verify virtual environment is active: `source venv/bin/activate` |
| `No search results` | DuckDuckGo API rate limited, try waiting or use SerpAPI |

---

## Next Steps After Testing

- [ ] Understand the code structure
- [ ] Read the full guide: `AI_Research_Agent_Complete_Guide.md`
- [ ] Add error handling improvements
- [ ] Implement RAG with vector database
- [ ] Create FastAPI web interface
- [ ] Deploy to cloud (Heroku/AWS)
- [ ] Add to GitHub portfolio

---

## Useful Commands Reference

```bash
# Activate virtual environment
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows

# Run the project
python main.py

# View logs
tail -f logs/agent.log          # macOS/Linux
type logs\agent.log             # Windows

# Test imports
python -c "import <module_name>"

# List installed packages
pip list

# Update a package
pip install --upgrade <package>

# Freeze requirements
pip freeze > requirements.txt

# Deactivate environment
deactivate
```

---

## 🎯 Success Criteria

You'll know everything is working when:

✅ Virtual environment is active
✅ All dependencies installed without errors
✅ `.env` file has valid API key
✅ Running `python main.py` starts the interactive agent
✅ Agent responds to queries with search results
✅ No errors in logs
✅ Can type "quit" to exit

---

## 📞 Need Help?

1. Check the full guide: `AI_Research_Agent_Complete_Guide.md`
2. Review error messages in `logs/agent.log`
3. Verify API key is valid at https://console.anthropic.com
4. Check internet connection
5. Try re-installing dependencies: `pip install -r requirements.txt --force-reinstall`

**Good luck! You've got this! 🚀**
