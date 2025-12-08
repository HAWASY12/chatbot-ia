# backend/app/main.py
import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv

from app.db.database import init_db
from app.db.models import save_conversation, get_stats
from app.services.openai_client import ask_gpt

# Charger les variables d'environnement
load_dotenv()

# Initialiser la base de données
init_db()

# Créer l'application FastAPI
app = FastAPI(title="Chatbot Restaurant - Backend")

# Modèle de message
class Message(BaseModel):
    message: str
    user_id: str = "guest"
    channel: str = "web"  # ex: web, whatsapp

@app.post("/chat")
async def chat(msg: Message):
    """
    Endpoint pour envoyer un message au chatbot.
    """
    texte = (msg.message or "").strip()
    if not texte:
        raise HTTPException(status_code=400, detail="Message vide")

    # Prompt système pour le modèle GPT
    system_prompt = (
        "Tu es un assistant pour un restaurant. "
        "Réponds clairement, de manière concise, et propose la réservation si nécessaire."
    )

    # Appel à la fonction ask_gpt (mode simulation ou réel)
    reply = await ask_gpt(texte, system_prompt=system_prompt)

    # Sauvegarde de la conversation en base
    save_conversation(
        user_id=msg.user_id,
        user_message=texte,
        bot_reply=reply,
        channel=msg.channel
    )

    return {"reply": reply}

@app.get("/stats")
def stats():
    """
    Endpoint pour récupérer des statistiques sur les conversations.
    """
    return get_stats()

@app.post("/chat")
async def chat(msg: Message):
    try:
        texte = (msg.message or "").strip()
        if not texte:
            raise HTTPException(status_code=400, detail="Message vide")

        system_prompt = "Tu es un assistant pour un restaurant. Réponds clairement, de manière concise, et propose la réservation si nécessaire."
        reply = await ask_gpt(texte, system_prompt=system_prompt)

        save_conversation(user_id=msg.user_id, user_message=texte, bot_reply=reply, channel=msg.channel)
        return {"reply": reply}

    except Exception as e:
        print("Erreur backend:", e)  # affichera l'erreur dans le terminal
        raise HTTPException(status_code=500, detail=str(e))
