from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from backend.routes import router

app = FastAPI(
    title="Agentic Blog Writer API",
    version="1.0.0",
)

app.include_router(router)

app.mount(
    "/images",
    StaticFiles(directory="backend/static/generated_images"),
    name="images",
)