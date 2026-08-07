# ✍️ Agentic Blog Writer

An AI-powered multi-agent blog generation system built with **LangGraph**, **FastAPI**, and **Streamlit** that automatically plans, researches, validates evidence, and generates publication-ready blog posts.

Unlike traditional single-prompt blog generators, this project uses a structured **multi-agent workflow** where specialized agents independently plan the article, decide whether web research is required, gather supporting evidence, validate the retrieved information, and finally write the article.

---

# 🚀 Features

- 🤖 Multi-agent workflow using LangGraph
- 📝 AI planner for blog structure generation
- 🌐 Automatic web research using Tavily Search
- ✅ Evidence processing and validation
- 🔁 Conditional research retry mechanism
- ✍️ Publication-ready Markdown generation
- 📈 SEO title generation
- 📄 Meta description generation
- 🖥️ FastAPI backend with REST API
- 🎯 Streamlit frontend
- 📦 Structured outputs using Pydantic
- 💾 Download generated blog as Markdown

---

# 🏗️ Architecture

```text
                  User
                    │
                    ▼
             Streamlit Frontend
                    │
             HTTP Request (REST)
                    │
                    ▼
              FastAPI Backend
                    │
                    ▼
             LangGraph Workflow
                    │
        ┌───────────┴───────────┐
        │                       │
        ▼                       ▼
   Planner Agent          Research Needed?
                                │
                     ┌──────────┴──────────┐
                     │                     │
                    Yes                    No
                     │                     │
                     ▼                     ▼
             Tavily Web Search         Writer
                     │
                     ▼
           Evidence Processing
                     │
           Evidence Sufficient?
              │               │
             No              Yes
              │               │
              ▼               ▼
         Planner Retry      Writer
                                │
                                ▼
                         Final Response
```

---

# 🛠 Tech Stack

| Component | Technology |
|-----------|------------|
| Workflow | LangGraph |
| LLM | Groq |
| Backend | FastAPI |
| Frontend | Streamlit |
| Search | Tavily Search |
| Validation | Pydantic |
| HTTP Client | HTTPX |
| Language | Python |
| Dependency Manager | uv |

---

# 📂 Project Structure

```text
agentic-blog-writer/
│
├── backend/
│   ├── api.py
│   ├── graph.py
│   ├── llm.py
│   ├── prompts.py
│   ├── routes.py
│   ├── schemas.py
│   ├── utils.py
│   └── services/
│
├── frontend/
│   └── streamlit_app.py
│
├── pyproject.toml
├── uv.lock
└── README.md
```

---

# ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/akk-026/agentic-blog-writer.git
cd agentic-blog-writer
```

### Install dependencies

```bash
uv sync
```

### Create a `.env` file

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

---

# ▶️ Running the Project

### Start the FastAPI backend

```bash
uv run main.py
```

### In another terminal, start the Streamlit frontend

```bash
uv run streamlit run frontend/streamlit_app.py
```

Open your browser:

```
http://localhost:8501
```

FastAPI documentation:

```
http://127.0.0.1:8000/docs
```

---

# 🔄 Workflow

### User Request

> Explain Segment Trees.

↓

### Planner Agent

- Determines whether external research is required
- Generates the blog outline
- Creates search queries (if needed)

↓

### Tavily Search

Retrieves relevant web sources.

↓

### Evidence Processing

- Removes duplicate sources
- Evaluates evidence quality
- Retries search if evidence is insufficient

↓

### Writer Agent

Generates:

- Complete Markdown article
- SEO title
- Meta description

↓

### Final Blog

Displayed in Streamlit and downloadable as a Markdown file.

---

# ✨ Current Features

- Multi-agent LangGraph workflow
- Conditional web research
- Evidence validation
- Automatic search retries
- Structured planning
- SEO metadata generation
- Markdown article generation
- FastAPI REST API
- Streamlit interface
- Markdown download

---

# 🚧 Future Improvements

- Grounded inline citations
- Streaming responses
- PDF export
- HTML export
- Multiple LLM providers
- LangSmith tracing
- Search result caching
- Persistent blog history
- User authentication

---

# 📸 Screenshots

Add screenshots or GIFs here.

Suggested screenshots:

- Home page
- Generated blog
- FastAPI Swagger (`/docs`)

---

# 📜 License

MIT License
