from fastapi import APIRouter
from pydantic import BaseModel
from ..services.rag import RagService


router = APIRouter()
rag_service = RagService()


class ChatRequest(BaseModel):
    message: str
    latitude: float | None = None
    longitude: float | None = None


@router.post("/")
async def chat(req: ChatRequest):
    response = await rag_service.answer_question(req.message, geo=(req.latitude, req.longitude))
    return {"answer": response}


