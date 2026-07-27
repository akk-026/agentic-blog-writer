# ✍️ Agentic Blog Writer

An AI-powered multi-agent blog generation system built with **LangGraph**, **FastAPI**, and **Streamlit** that automatically plans, researches, validates evidence, generates publication-ready blog posts, and creates AI-powered illustrations.

Unlike traditional single-prompt generators, this project uses a structured multi-agent workflow where an LLM first plans the article, decides whether web research is required, gathers supporting evidence, writes the final article, and generates relevant illustrations.

---

# 🚀 Features

- 🤖 Multi-agent workflow using LangGraph
- 📝 AI planner for blog structure generation
- 🌐 Automatic web research using Tavily Search
- ✅ Evidence processing and validation
- 🔁 Conditional research retry mechanism
- ✍️ Publication-ready markdown generation
- 📈 SEO title generation
- 📄 Meta description generation
- 🎨 AI-powered image generation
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
                      Image Generation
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
| Image Generation | Hugging Face Inference API |
| HTTP Client | HTTPX |
| Environment | Python |
| Dependency Manager | uv |

---

# 📂 Project Structure

```text
agentic-blog-writer/
│
├── backend/
│   ├── api.py
│   ├── routes.py
│   ├── graph.py
│   ├── llm.py
│   ├── prompts.py
│   ├── schemas.py
│   ├── utils.py
│   ├── nodes/
│   │     └── image_node.py
│   ├── services/
│   │     └── image_generator.py
│   └── static/
│
├── frontend/
│   └── streamlit_app.py
│
├── test_image.py
├── test_tavily.py
├── pyproject.toml
├── uv.lock
└── README.md
```

---

# ⚙️ Installation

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
HF_TOKEN=your_huggingface_token
```

---

# ▶️ Running the Project

Start the FastAPI backend

```bash
uv run main.py
```

In another terminal, start the Streamlit frontend

```bash
uv run streamlit run frontend/streamlit_app.py
```

Open your browser:

```
http://localhost:8501
```

FastAPI documentation is available at:

```
http://127.0.0.1:8000/docs
```

---

# 🔄 Workflow

### User Request

> Explain Segment Trees with illustrations.

↓

### Planner Agent

- Determines whether web research is required
- Generates article outline
- Creates search queries

↓

### Tavily Search

- Retrieves relevant sources

↓

### Evidence Processing

- Removes duplicate information
- Validates evidence quality
- Retries search when necessary

↓

### Writer Agent

Generates

- Complete Markdown article
- SEO title
- Meta description
- Image prompts

↓

### Image Generation

Creates AI-generated illustrations relevant to the article.

↓

### Final Blog

Displayed in Streamlit with downloadable Markdown.

---

# ✨ Current Features

- Multi-agent LangGraph workflow
- FastAPI REST API
- Streamlit interface
- Automatic web research
- Evidence validation
- Conditional retry logic
- Markdown generation
- SEO metadata generation
- AI image generation
- Markdown download

---

# 🚧 Future Improvements

- Grounded inline citations
- Multiple LLM providers
- Pollinations.ai image generation
- LangSmith tracing
- Streaming responses
- PDF & HTML export
- Search result caching
- User authentication
- Persistent blog history

---

# 📸 Screenshots

> Add screenshots or GIFs here.

Suggested screenshots:

- Home page
- Generated blog
- Generated illustrations
- FastAPI Swagger (`/docs`)

---

# 📜 License

MIT License
