from __future__ import annotations

from dataclasses import dataclass

from google import genai
from google.genai import types


@dataclass
class LLMClient:
    api_key: str
    model: str
    use_mock: bool = False

    def _mock_response(self, prompt: str) -> str:
        if "Return:" in prompt:
            return (
                "Title: Build a Practical GenAI Blog Generator in Python\n"
                "- Why GenAI blogging tools matter\n"
                "- Project setup and architecture\n"
                "- Prompt design for quality output\n"
                "- Implementing the Python generator\n"
                "- Improving SEO and readability\n"
                "- Testing, edge cases, and hardening\n"
                "- FAQ\n"
                "- Final thoughts"
            )

        return (
            "# Build a Practical GenAI Blog Generator in Python\n\n"
            "Modern content workflows can benefit from automation when quality remains high. "
            "This article walks through a simple but production-ready Python setup for generating "
            "blog posts with a language model.\n\n"
            "## Why GenAI blogging tools matter\n"
            "A focused assistant can help reduce drafting time while preserving editorial control.\n\n"
            "## Project setup and architecture\n"
            "Split responsibilities into request models, prompt templates, and an LLM client.\n\n"
            "## Prompt design for quality output\n"
            "Use specific audience, tone, and structure constraints to improve consistency.\n\n"
            "## Implementing the Python generator\n"
            "Use a two-step process: first create an outline, then generate the full post.\n\n"
            "## Improving SEO and readability\n"
            "Include keywords naturally, short paragraphs, and actionable headings.\n\n"
            "## Testing, edge cases, and hardening\n"
            "Add mock mode and validate input to keep local development reliable.\n\n"
            "## FAQ\n"
            "### Can I run this without an API key?\n"
            "Yes, pass --mock to produce deterministic sample output.\n\n"
            "## Final thoughts\n"
            "Treat AI output as a draft and apply editorial review before publishing."
        )

    def complete(self, prompt: str, system: str = "You are a helpful writing assistant.") -> str:
        if self.use_mock:
            return self._mock_response(prompt)

        client = genai.Client(api_key=self.api_key)
        tried_models: list[str] = []
        candidate_models = [self.model, "gemini-2.0-flash", "gemini-2.5-flash"]
        last_error: Exception | None = None

        for model_name in candidate_models:
            if model_name in tried_models:
                continue

            tried_models.append(model_name)
            try:
                response = client.models.generate_content(
                    model=model_name,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        temperature=0.7,
                        system_instruction=system,
                    ),
                )
                return response.text or ""
            except Exception as exc:  # noqa: BLE001
                last_error = exc

        raise RuntimeError(
            f"Failed to generate content with models {tried_models}: {last_error}"
        )
