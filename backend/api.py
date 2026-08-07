from fastapi import FastAPI

from backend.routes import router

app = FastAPI(
    title="Agentic Blog Writer API",
    version="1.0.0",
)

app.include_router(router)