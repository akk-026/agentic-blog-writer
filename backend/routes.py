from fastapi import APIRouter

from backend.graph import app as graph_app, create_initial_state
from backend.schemas import BlogRequest

router = APIRouter()


@router.get("/health")
def health():
    return {
        "status": "ok",
        "service": "Agentic Blog Writer API",
    }


@router.post("/generate")
def generate_blog(request: BlogRequest):
    state = create_initial_state(request)

    result = graph_app.invoke(state)

    article = result["article"]

    return {
    "seo_title": article.seo_title,
    "meta_description": article.meta_description,
    "markdown": article.markdown,
    "image_prompts": article.image_prompts,
    "generated_images": result["generated_images"],
}