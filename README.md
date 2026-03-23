# Python GenAI Blog Generator (Frontend + Backend)

A full-stack GenAI project that generates complete blog posts in markdown using Gemini.

## Features

- FastAPI backend with REST API
- Responsive frontend UI
- Topic-to-blog generation via CLI or web UI
- Two-stage pipeline (outline -> full article)
- SEO keyword support
- Optional FAQ section toggle
- Mock mode for local/offline testing

## Setup

1. Create and activate a Python environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Configure environment variables:

```bash
cp .env.example .env
```

Then add your Gemini key in `.env`.

## Run Locally (Frontend + Backend)

```bash
uvicorn webapp:app --reload --port 8000
```

Open `http://127.0.0.1:8000` in your browser.

The frontend calls backend endpoint `POST /api/generate`.

## Deploy (Frontend + Backend)

This project deploys as a single web service where FastAPI serves both:

- Frontend at `/`
- Backend API at `/api/generate`

### Render (recommended)

1. Push this `blogGen` folder to GitHub.
2. In Render, create a new Blueprint or Web Service from this repo.
3. Set root directory to `blogGen` (if repo has multiple folders).
4. Render will use `render.yaml` automatically.
5. Add environment variable:
   - `GEMINI_API_KEY` = your real key
6. Deploy.

Start command in production:

```bash
uvicorn webapp:app --host 0.0.0.0 --port $PORT
```

### Railway/Other PaaS

- `Procfile` is included.
- Use the same env vars:
  - `GEMINI_API_KEY`
  - `GEMINI_MODEL` (optional, default: `gemini-2.0-flash`)

## Usage

Generate a real article (uses Gemini):

```bash
python main.py generate "How to build a RAG app in Python" \
  --tone practical \
  --audience "Python developers" \
  --words 1400 \
  --keywords "RAG,vector database,embeddings" \
  --output output/rag_blog.md
```

Generate sample output without API key:

```bash
python main.py generate "Intro to AI agents" --mock
```

## Project Structure

```text
blogGen/
  blog_generator/
    cli.py
    config.py
    generator.py
    llm_client.py
    models.py
    prompts.py
  main.py
  webapp.py
  frontend/
    index.html
    styles.css
    app.js
  requirements.txt
  .env.example
```
# blog-generator
