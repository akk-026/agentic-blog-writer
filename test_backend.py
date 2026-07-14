from backend.graph import app, create_initial_state
from backend.schemas import BlogRequest


request = BlogRequest(
    topic="What is Retrieval-Augmented Generation (RAG)?",
    audience="Software Engineers",
    tone="Professional",
    blog_type="guide",
    target_words=1000,
)

state = create_initial_state(request)

result = app.invoke(state)

article = result.get("article")

if article:
    print("\n" + "=" * 80)
    print("SEO TITLE")
    print("=" * 80)
    print(article.seo_title)

    print("\n" + "=" * 80)
    print("META DESCRIPTION")
    print("=" * 80)
    print(article.meta_description)

    print("\n" + "=" * 80)
    print("IMAGE PROMPTS")
    print("=" * 80)
    for prompt in article.image_prompts:
        print("-", prompt)

    print("\n" + "=" * 80)
    print("MARKDOWN")
    print("=" * 80)
    print(article.markdown)

else:
    print(result)