from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

def get_client() -> OpenAI:
    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT", "").rstrip("/")
    return OpenAI(
        base_url=f"{endpoint}/openai/v1",
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    )

def get_deployment() -> str:
    return os.getenv("AZURE_OPENAI_DEPLOYMENT", "Phi-4-mini-instruct")
