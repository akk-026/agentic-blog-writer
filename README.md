# ✍️ Agentic Blog Writer

An AI-powered blog writing system built with **LangGraph** that plans, researches, validates evidence, and generates publication-ready technical blog posts.

Unlike traditional single-prompt generators, this project uses a multi-stage workflow where an LLM first plans the article, decides whether web research is required, gathers supporting evidence, and finally writes the complete blog.

---

## Features

- AI planner for blog structure
- Automatic web research using Tavily Search
- Evidence processing and validation
- Conditional research retries
- SEO title generation
- Meta description generation
- Image prompt generation for diagrams and illustrations
- Streamlit web interface
- Structured outputs using Pydantic
- LangGraph workflow orchestration

---

## Architecture

```text
                User
                  │
                  ▼
            Planner Agent
                  │
                  │
        Need Research?
          /           \
        Yes            No
         │              │
         ▼              ▼
   Tavily Web Search   Writer
         │
         ▼
  Evidence Processing
         │
  Evidence Sufficient?
      /            \
    No              Yes
     │                │
     ▼                ▼
 Planner Retry      Writer
        ▲
        │
    (Max 2 retries)

              │
              ▼
        Final Blog Article
```

---

## Tech Stack

| Component | Technology |
|-----------|------------|
| Workflow | LangGraph |
| LLM | Groq |
| Search | Tavily Search |
| Frontend | Streamlit |
| Validation | Pydantic |
| Environment | Python 3.11 |
| Dependency Manager | uv |

---

## Project Structure

```text
agentic-blog-writer/

backend/
│
├── graph.py
├── llm.py
├── prompts.py
├── schemas.py
├── utils.py
└── __init__.py

frontend/
└── streamlit_app.py

test_backend.py
test_tavily.py

pyproject.toml
README.md
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/akk-026/agentic-blog-writer.git
cd agentic-blog-writer
```

Install dependencies

```bash
uv sync
```

Create a `.env` file

```env
GROQ_API_KEY=your_groq_key
TAVILY_API_KEY=your_tavily_key
```

---

## Run the application

```bash
uv run streamlit run frontend/streamlit_app.py
```

---

## Example Workflow

User Request

> Explain Segment Trees with diagrams.

↓

Planner

- Determines if research is needed
- Creates article outline
- Generates search queries

↓

Search

- Retrieves relevant information using Tavily

↓

Evidence Processing

- Removes duplicate sources
- Validates evidence quality
- Retries search if necessary

↓

Writer

Generates:

- Complete markdown article
- SEO title
- Meta description
- Image prompts

---

## Current Features

- Planner Agent
- Web Search Integration
- Evidence Validation
- Automatic Retry Logic
- Technical Blog Generation
- SEO Metadata Generation
- Image Prompt Generation
- Streamlit UI

---

## Planned Improvements

- Grounded inline citations
- AI-generated diagrams
- LangSmith tracing
- Streaming responses
- Blog export (PDF/HTML)
- Search result caching

---

## Screenshots

(Add screenshots here)

---

## License

MIT
