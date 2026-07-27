from backend.services.image_generator import generate_images


def image_node(state):
    image_urls = generate_images(state["article"].image_prompts)

    return {
        "generated_images": image_urls
    }