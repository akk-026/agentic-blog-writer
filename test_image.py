from backend.services.image_generator import generate_images

urls = generate_images(
    [
        "A clean flat illustration explaining how LangGraph works with planner, search, evidence, and writer."
    ]
)

print(urls)