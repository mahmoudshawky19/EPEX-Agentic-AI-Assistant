import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq


load_dotenv()


class LLMService:

    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        self.model = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
        self.temperature = float(os.getenv("TEMPERATURE", "0.7"))

        if not self.api_key:
            raise ValueError("GROQ_API_KEY is not configured")

        self.llm = ChatGroq(
            api_key=self.api_key,
            model=self.model,
            temperature=self.temperature
        )

    def get_llm(self):
        return self.llm