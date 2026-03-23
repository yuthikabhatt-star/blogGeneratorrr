from __future__ import annotations

from .models import BlogRequest


def build_outline_prompt(request: BlogRequest) -> str:
    keyword_text = ", ".join(request.keywords) if request.keywords else "none"
    return f"""
You are an expert technical content strategist.

Create a concise, SEO-aware blog outline.

Requirements:
- Topic: {request.topic}
- Tone: {request.tone}
- Audience: {request.audience}
- Target word count: {request.target_word_count}
- Keywords to naturally include: {keyword_text}
- Include FAQ section: {'yes' if request.include_faq else 'no'}

Return:
1) A compelling title.
2) 6-10 section headings as bullet points.
""".strip()


def build_article_prompt(request: BlogRequest, title: str, outline: list[str]) -> str:
    outline_block = "\n".join(f"- {item}" for item in outline)
    keyword_text = ", ".join(request.keywords) if request.keywords else "none"
    return f"""
Write a complete, publication-ready markdown blog post.

Use this guidance:
- Title: {title}
- Topic: {request.topic}
- Tone: {request.tone}
- Audience: {request.audience}
- Target word count: around {request.target_word_count} words
- Keywords: {keyword_text}

Use this outline exactly as the structure:
{outline_block}

Constraints:
- Use clear markdown headings.
- Include practical examples where relevant.
- Keep paragraphs short and readable.
- Add a brief conclusion with actionable next steps.
""".strip()
