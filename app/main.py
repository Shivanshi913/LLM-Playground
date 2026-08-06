from fastapi import FastAPI

from routes.ai_routes import router

app = FastAPI(
    title="LLM Playground",
    version="1.0",
)

app.include_router(router)