import os
import asyncio
from openai import OpenAI
from dotenv import load_dotenv

# Charger automatiquement les variables d'environnement depuis .env
load_dotenv()
# --- MODE SIMULATION POUR NE PAS CONSOMMER DE CRÉDITS ---
USE_FAKE_GPT = True

async def ask_gpt(message: str, system_prompt: str = ""):
    if USE_FAKE_GPT:
        # Réponse simulée intelligente
        if message.lower() in ["bonjour", "salut", "hello"]:
            return "Bonjour ! Comment puis-je vous aider aujourd’hui ?"

        return f"[FAKE GPT] Je réponds à : {message}"


