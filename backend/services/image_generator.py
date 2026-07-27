from __future__ import annotations

import os
import uuid
from pathlib import Path

from dotenv import load_dotenv
from huggingface_hub import InferenceClient

load_dotenv()

client = InferenceClient(
    provider="hf-inference",
    api_key=os.getenv("HF_TOKEN"),
)

MODEL = "stabilityai/stable-diffusion-3-medium-diffusers"

OUTPUT_DIR = Path("backend/static/generated_images")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def enhance_prompt(prompt: str) -> str:
    return (
        f"{prompt}. "
        "Modern editorial illustration. "
        "Semi-realistic digital painting. "
        "Professional technology magazine style. "
        "Elegant composition. "
        "Soft cinematic lighting. "
        "Highly detailed. "
        "Premium quality artwork. "
        "Balanced colours. "
        "Minimal clean background. "
        "No text. "
        "No letters. "
        "No numbers. "
        "No captions. "
        "No labels. "
        "No logo. "
        "No watermark. "
        "16:9 aspect ratio."
    )


def generate_images(prompts: list[str]) -> list[str]:

    image_urls = []

    for prompt in prompts:

        image = client.text_to_image(
            prompt=enhance_prompt(prompt),   # <-- use enhanced prompt
            model=MODEL,
        )

        filename = f"{uuid.uuid4().hex}.png"

        filepath = OUTPUT_DIR / filename

        image.save(filepath)

        image_urls.append(f"/images/{filename}")

    return image_urls