from google import genai
from loguru import logger

class LLMInterface:
    def __init__(self, api_key, model="gemini-3.6-flash"):
        self.client = genai.Client(api_key=api_key)
        self.model = model
        self.chat = self.client.chats.create(model=self.model)

    def ask(self, prompt: str, context: str = "") -> str:
        full_prompt = f"{context}\n\nQuestion: {prompt}" if context else prompt
        try:
            response = self.chat.send_message(full_prompt)
            return response.text
        except Exception as e:
            logger.error(f"LLM error: {e}")
            return f"Error: {str(e)}"