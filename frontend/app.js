const form = document.getElementById("blog-form");
const statusEl = document.getElementById("status");
const resultEl = document.getElementById("result");
const titleEl = document.getElementById("title");
const outlineEl = document.getElementById("outline");
const articleOutputEl = document.getElementById("articleOutput");
const submitBtn = document.getElementById("submitBtn");

function setStatus(message, isError = false) {
  statusEl.textContent = message;
  statusEl.style.color = isError ? "#9f211f" : "#27353d";
}

function parseKeywords(value) {
  return value
    .split(",")
    .map((part) => part.trim())
    .filter(Boolean);
}

function cleanInlineMarkdown(text) {
  return text
    .replace(/`([^`]+)`/g, "$1")
    .replace(/\*\*([^*]+)\*\*/g, "$1")
    .replace(/__([^_]+)__/g, "$1")
    .replace(/\*([^*]+)\*/g, "$1")
    .replace(/_([^_]+)_/g, "$1")
    .replace(/\[([^\]]+)\]\(([^)]+)\)/g, "$1");
}

function renderReadableArticle(markdown) {
  articleOutputEl.innerHTML = "";

  const blocks = markdown
    .replace(/\r\n/g, "\n")
    .split(/\n\s*\n/)
    .map((block) => block.trim())
    .filter(Boolean);

  blocks.forEach((block) => {
    const headingMatch = block.match(/^#{1,6}\s+(.+)$/);
    if (headingMatch) {
      const h = document.createElement("h3");
      h.textContent = cleanInlineMarkdown(headingMatch[1].trim());
      articleOutputEl.appendChild(h);
      return;
    }

    const lines = block
      .split("\n")
      .map((line) =>
        line
          .replace(/^[-*+]\s+/, "")
          .replace(/^\d+\.\s+/, "")
          .trim(),
      )
      .filter(Boolean);

    if (!lines.length) {
      return;
    }

    const p = document.createElement("p");
    p.textContent = cleanInlineMarkdown(lines.join(" "));
    articleOutputEl.appendChild(p);
  });
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();

  const payload = {
    topic: document.getElementById("topic").value.trim(),
    tone: document.getElementById("tone").value.trim() || "informative",
    audience:
      document.getElementById("audience").value.trim() || "general developers",
    words: Number(document.getElementById("words").value) || 1200,
    keywords: parseKeywords(document.getElementById("keywords").value),
    include_faq: document.getElementById("includeFaq").checked,
    mock: document.getElementById("mock").checked,
  };

  submitBtn.disabled = true;
  setStatus("Generating blog draft...");
  resultEl.classList.add("hidden");

  try {
    const response = await fetch("/api/generate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    const raw = await response.text();
    let data = null;
    try {
      data = raw ? JSON.parse(raw) : null;
    } catch {
      data = null;
    }

    if (!response.ok) {
      throw new Error(data?.detail || raw || "Generation failed");
    }

    if (!data) {
      throw new Error("Server returned an empty response");
    }

    titleEl.textContent = data.title;
    outlineEl.innerHTML = "";
    data.outline.forEach((item) => {
      const li = document.createElement("li");
      li.textContent = item;
      outlineEl.appendChild(li);
    });
    renderReadableArticle(data.content_markdown || "");
    resultEl.classList.remove("hidden");
    setStatus("Done. The article is now shown in clean reading format.");
  } catch (error) {
    setStatus(error.message || "Something went wrong", true);
  } finally {
    submitBtn.disabled = false;
  }
});
