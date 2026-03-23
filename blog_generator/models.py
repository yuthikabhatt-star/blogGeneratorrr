from __future__ import annotations

from pydantic import BaseModel, Field


class BlogRequest(BaseModel):
    topic: str = Field(..., min_length=3)
    tone: str = "informative"
    audience: str = "general developers"
    target_word_count: int = 1200
    keywords: list[str] = Field(default_factory=list)
    include_faq: bool = True


class BlogResult(BaseModel):
    title: str
    outline: list[str]
    content_markdown: str
