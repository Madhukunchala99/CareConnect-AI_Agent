
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.api.routes import router


app = FastAPI(
    title="Healthcare AI Patient Support Agent",
    description="AI-powered patient support using LangChain, LangGraph and Gemini.",
    version="1.0.0"
)

# Frontend folder location
FRONTEND_DIR = Path(__file__).resolve().parents[1] / "careconnect_frontend"

# Serve CSS and JavaScript files
app.mount(
    "/static",
    StaticFiles(directory=FRONTEND_DIR / "static"),
    name="static"
)


# Serve the website homepage
@app.get("/")
def home():
    return FileResponse(FRONTEND_DIR / "index.html")


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


# Keep the existing AI agent API
app.include_router(router)
