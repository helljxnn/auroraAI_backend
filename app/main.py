from fastapi import FastAPI
from app.routers import user_router, chat_router

app = FastAPI(title="Chatbot API")

# Incluir rutas
app.include_router(user_router.router, prefix="/api/users", tags=["Users"])
app.include_router(chat_router.router, prefix="/api/chat", tags=["Chat"])

@app.get("/")
def root():
    return {"message": "API AuroraAI en funcionamiento 🚀"}
