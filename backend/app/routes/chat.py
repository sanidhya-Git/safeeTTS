from fastapi import APIRouter
from pydantic import BaseModel
from app.agents.safee_agent import chat

router = APIRouter()

class ChatRequest(BaseModel):
    message: str

@router.post("/chat")

def chat_api(req: ChatRequest):

    response = chat(req.message)

    return {"response": response}