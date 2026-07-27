from __future__ import annotations

import httpx
import streamlit as st

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="AI Blog Writer",
    page_icon="✍️",
    layout="wide",
)

st.title("✍️ AI Blog Writer")
st.caption("Planner → Research → Writer (LangGraph + FastAPI)")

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
        min_value=500,
        max_value=3000,
        value=1200,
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

    payload = {
        "topic": topic,
        "audience": audience,
        "tone": tone,
        "blog_type": blog_type,
        "target_words": target_words,
    }

    progress = st.empty()
    progress.info("🧠 Planning, researching and writing...")

    try:

        response = httpx.post(
            f"{API_URL}/generate",
            json=payload,
            timeout=300,
        )

        response.raise_for_status()

        article = response.json()
        progress.success("✅ Blog generated!")
        st.divider()

        st.subheader("Blog")
        st.markdown(article["markdown"])

        st.divider()

        st.subheader("Illustrations")

        if article.get("generated_images"):
            for image in article["generated_images"]:
                st.image(
                    f"{API_URL}{image}",
                    use_container_width=True,
                )
        else:
            st.info("No illustrations generated.")

        st.download_button(
            label="Download Markdown",
            data=article["markdown"],
            file_name="blog.md",
            mime="text/markdown",
        )
    except httpx.ConnectError:
        progress.empty()
        st.error(
            "Could not connect to the FastAPI backend.\n\n"
            "Make sure it is running with:\n\n"
            "`uv run main.py`"
        )

    except httpx.HTTPStatusError as e:
        progress.empty()
        st.error(f"Backend returned an error:\n\n{e.response.text}")

    except Exception as e:
        progress.empty()
        st.exception(e)