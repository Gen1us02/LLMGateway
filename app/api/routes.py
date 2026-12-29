from fastapi.routing import APIRouter
from fastapi.responses import PlainTextResponse
from app.schemas import ChatRequest

router = APIRouter()


@router.post("/chat/completions")
async def provide_completion(data: ChatRequest):
    pass


@router.get("/health", response_class=PlainTextResponse)
async def health() -> str:
    return "ok"
