from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from blog_generator.config import get_gemini_api_key, get_gemini_model
from blog_generator.generator import generate_blog
from blog_generator.llm_client import LLMClient
from blog_generator.models import BlogRequest


BASE_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = BASE_DIR / "frontend"

app = FastAPI(title="BLOG GENERATOR", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class GenerateRequest(BaseModel):
    topic: str = Field(..., min_length=3)
    tone: str = "informative"
    audience: str = "general developers"
    words: int = 1200
    keywords: list[str] = Field(default_factory=list)
    include_faq: bool = True
    mock: bool = False


class GenerateResponse(BaseModel):
    title: str
    outline: list[str]
    content_markdown: str


@app.get("/")
def home() -> FileResponse:
    return FileResponse(FRONTEND_DIR / "index.html")


@app.post("/api/generate", response_model=GenerateResponse)
def generate(payload: GenerateRequest) -> GenerateResponse:
    api_key = get_gemini_api_key()
    if not payload.mock and not api_key:
        raise HTTPException(status_code=400, detail="GEMINI_API_KEY not set. Use mock mode or set key.")

    request = BlogRequest(
        topic=payload.topic,
        tone=payload.tone,
        audience=payload.audience,
        target_word_count=payload.words,
        keywords=payload.keywords,
        include_faq=payload.include_faq,
    )

    client = LLMClient(
        api_key=api_key or "",
        model=get_gemini_model(),
        use_mock=payload.mock,
    )

    try:
        result = generate_blog(request, client)
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=502, detail=f"Generation failed: {exc}") from exc

    return GenerateResponse(
        title=result.title,
        outline=result.outline,
        content_markdown=result.content_markdown,
    )


app.mount("/frontend", StaticFiles(directory=str(FRONTEND_DIR)), name="frontend")
