
from langchain_google_genai import ChatGoogleGenerativeAI

from app.config import GEMINI_API_KEY


def get_llm():
    """Initialize Gemini chat model."""

    if not GEMINI_API_KEY:
        raise ValueError("Gemini API key is missing.")

    return ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=GEMINI_API_KEY,
        temperature=0.2
    )
