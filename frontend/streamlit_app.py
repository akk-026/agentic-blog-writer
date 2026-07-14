from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT))
import streamlit as st

from backend.graph import app, create_initial_state
from backend.schemas import BlogRequest


st.set_page_config(
    page_title="AI Blog Writer",
    page_icon="✍️",
    layout="wide",
)

st.title("✍️ AI Blog Writer")
st.caption("Planner → Research → Writer (LangGraph)")


with st.sidebar:
    st.header("Blog Settings")

    topic = st.text_input(
        "Topic",
        placeholder="What is Retrieval-Augmented Generation?",
    )

    audience = st.text_input(
        "Audience",
        value="Software Engineers",
    )

    tone = st.selectbox(
        "Tone",
        [
            "Professional",
            "Casual",
            "Technical",
            "Beginner Friendly",
        ],
    )

    blog_type = st.selectbox(
        "Blog Type",
        [
            "guide",
            "tutorial",
            "comparison",
            "news",
            "opinion",
            "listicle",
        ],
    )

    target_words = st.slider(
        "Target Words",
        500,
        3000,
        1200,
        step=100,
    )

    generate = st.button(
        "Generate Blog",
        type="primary",
        use_container_width=True,
    )


if generate:

    if not topic.strip():
        st.error("Please enter a topic.")
        st.stop()

    request = BlogRequest(
        topic=topic,
        audience=audience,
        tone=tone,
        blog_type=blog_type,
        target_words=target_words,
    )

    state = create_initial_state(request)

    progress = st.empty()

    progress.info("🧠 Planning...")

    try:

        result = app.invoke(state)

        article = result["article"]

        progress.success("✅ Blog generated!")

        st.divider()

        st.subheader("SEO Title")
        st.write(article.seo_title)

        st.subheader("Meta Description")
        st.write(article.meta_description)

        st.subheader("Image Prompts")

        for prompt in article.image_prompts:
            st.markdown(f"- {prompt}")

        st.divider()

        st.subheader("Blog")

        st.markdown(article.markdown)

        st.download_button(
            "Download Markdown",
            article.markdown,
            file_name="blog.md",
            mime="text/markdown",
        )

    except Exception as e:
        progress.empty()
        st.exception(e)