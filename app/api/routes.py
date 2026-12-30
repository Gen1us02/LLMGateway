from fastapi.routing import APIRouter
from app.api.deps import RouterDep
from fastapi.responses import PlainTextResponse
from app.schemas import ChatRequest

router = APIRouter()


@router.post("/chat/completions")
async def provide_completion(request: ChatRequest, router: RouterDep):
    response = await router.acompletion(
        **request.model_dump(exclude_unset=True, exclude_none=True)
    )
    return response


@router.get("/health", response_class=PlainTextResponse)
async def health() -> str:
    return "ok"
