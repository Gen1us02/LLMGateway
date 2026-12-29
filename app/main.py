from fastapi import FastAPI
from app.api.routes import router
import uvicorn

app = FastAPI(
    title="LLM Gateway Project",
    summary="LLM proxy to call models from different providers.",
)

app.include_router(router)


if __name__ == "__main__":
    uvicorn.run("app.main:app", reload=True, port=8000, host="127.0.0.1")
