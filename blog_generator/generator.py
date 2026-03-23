from __future__ import annotations

from .llm_client import LLMClient
from .models import BlogRequest, BlogResult
from .prompts import build_article_prompt, build_outline_prompt


def _parse_outline_response(text: str) -> tuple[str, list[str]]:
    lines = [line.strip() for line in text.splitlines() if line.strip()]

    title = "Generated Blog Post"
    outline: list[str] = []

    for line in lines:
        lower = line.lower()
        if lower.startswith("title:"):
            title = line.split(":", 1)[1].strip() or title
            continue
        if line.startswith("-"):
            outline.append(line.lstrip("- ").strip())

    if not outline:
        outline = [
            "Introduction",
            "Core Concepts",
            "Implementation",
            "Best Practices",
            "Conclusion",
        ]

    return title, outline


def generate_blog(request: BlogRequest, client: LLMClient) -> BlogResult:
    outline_prompt = build_outline_prompt(request)
    outline_text = client.complete(
        outline_prompt,
        system="You are an expert content strategist and SEO editor.",
    )
    title, outline = _parse_outline_response(outline_text)

    article_prompt = build_article_prompt(request, title, outline)
    article_markdown = client.complete(
        article_prompt,
        system=(
            "You are a senior technical writer. Produce polished markdown that is clear, "
            "accurate, and useful."
        ),
    )

    return BlogResult(
        title=title,
        outline=outline,
        content_markdown=article_markdown,
    )
