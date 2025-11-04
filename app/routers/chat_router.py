from fastapi import APIRouter
from app.schemas.chat_schema import ChatMessage
from app.services.chat_service import get_bot_response

router = APIRouter()

@router.post("/")
def chat(message: ChatMessage):
    response = get_bot_response(message.text)
    return {"user_message": message.text, "bot_response": response}
