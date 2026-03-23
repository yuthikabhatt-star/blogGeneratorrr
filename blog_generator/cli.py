from __future__ import annotations

from pathlib import Path

import typer
from rich.console import Console

from .config import get_gemini_api_key, get_gemini_model
from .generator import generate_blog
from .llm_client import LLMClient
from .models import BlogRequest


app = typer.Typer(help="GenAI Blog Generator", no_args_is_help=True)
console = Console()


@app.callback()
def _root() -> None:
    """CLI root command."""



@app.command()
def generate(
    topic: str = typer.Argument(..., help="Blog topic"),
    tone: str = typer.Option("informative", help="Writing tone"),
    audience: str = typer.Option("general developers", help="Target audience"),
    words: int = typer.Option(1200, help="Approximate target word count"),
    keywords: str = typer.Option("", help="Comma-separated SEO keywords"),
    output: str = typer.Option("output/generated_blog.md", help="Output markdown file path"),
    no_faq: bool = typer.Option(False, help="Disable FAQ section in the generated article"),
    mock: bool = typer.Option(False, help="Use local deterministic mock output"),
) -> None:
    api_key = get_gemini_api_key()
    if not mock and not api_key:
        console.print("[red]GEMINI_API_KEY not set. Add it to .env or use --mock.[/red]")
        raise typer.Exit(code=1)

    request = BlogRequest(
        topic=topic,
        tone=tone,
        audience=audience,
        target_word_count=words,
        keywords=[k.strip() for k in keywords.split(",") if k.strip()],
        include_faq=not no_faq,
    )

    client = LLMClient(
        api_key=api_key or "",
        model=get_gemini_model(),
        use_mock=mock,
    )

    console.print("[cyan]Generating outline and article...[/cyan]")
    result = generate_blog(request, client)

    output_path = Path(output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(result.content_markdown, encoding="utf-8")

    console.print(f"[green]Saved:[/green] {output_path}")
    console.print(f"[green]Title:[/green] {result.title}")
    console.print("[green]Outline:[/green]")
    for i, item in enumerate(result.outline, start=1):
        console.print(f"  {i}. {item}")


if __name__ == "__main__":
    app()
