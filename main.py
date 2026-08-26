import os
import sys
from dotenv import load_dotenv
from loguru import logger
from src.agent import ResearchAgent

load_dotenv()

def main():
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        logger.error("GEMINI_API_KEY not found in .env file!")
        sys.exit(1)

    agent = ResearchAgent(api_key=api_key)
    agent.interactive_chat()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nShutting down...")
        sys.exit(0)