# backend/app/main.py
import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.db.database import init_db
from app.services.openai_client import ask_gpt
from app.db.models import save_conversation, get_stats
from dotenv import load_dotenv

app = FastAPI(title="Chatbot Restaurant - Backend")

# initialise la base localement
init_db()
load_dotenv()

class Message(BaseModel):
    message: str
    user_id: str = "guest"
    channel: str = "web"  # ex: web, whatsapp

@app.post("/chat")
async def chat(msg: Message):
    texte = (msg.message or "").strip()
    if not texte:
        raise HTTPException(status_code=400, detail="Message vide")

    system_prompt = "Tu es un assistant pour un restaurant. Réponds clairement, de manière concise, et propose la réservation si nécessaire."
    reply = await ask_gpt(texte, system_prompt=system_prompt)

    # Sauvegarde en base
    save_conversation(user_id=msg.user_id, user_message=texte, bot_reply=reply, channel=msg.channel)
    return {"reply": reply}

@app.get("/stats")
def stats():
    return get_stats()
