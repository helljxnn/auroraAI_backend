def get_bot_response(message: str) -> str:
    # Respuesta dummy (lógica inicial)
    if "hola" in message.lower():
        return "¡Hola! ¿Cómo estás? 😊"
    return "Lo siento, aún estoy aprendiendo a responder eso 🤖"
