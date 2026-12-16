import os
from pathlib import Path

from dotenv import load_dotenv

# Always load the project's .env, independent of the terminal's working directory.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env", override=False)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

LANGSMITH_TRACING = os.getenv("LANGSMITH_TRACING", "false").lower()
LANGSMITH_API_KEY = os.getenv("LANGSMITH_API_KEY")
LANGSMITH_PROJECT = os.getenv(
    "LANGSMITH_PROJECT",
    "healthcare-support-agent"
)

APP_NAME = "Healthcare AI Patient Support Agent"
APP_VERSION = "1.0.0"
