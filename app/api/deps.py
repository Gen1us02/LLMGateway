from fastapi import Depends
from app.services.llm import build_router
from litellm import Router
from typing import Annotated


def get_router() -> Router:
    router = build_router("./config/litellm_config.yaml")
    return router


RouterDep = Annotated[Router, Depends(get_router)]
