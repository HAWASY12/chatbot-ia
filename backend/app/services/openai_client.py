# backend/app/services/openai_client.py
import os
import asyncio
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

USE_FAKE_GPT = False

if not USE_FAKE_GPT:
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

async def ask_gpt(message: str, system_prompt: str = ""):
    if USE_FAKE_GPT:
        if message.lower() in ["bonjour", "salut", "hello"]:
            return "Bonjour ! Comment puis-je vous aider aujourd’hui ?"
        return f"[FAKE GPT] Je réponds à : {message}"

    loop = asyncio.get_event_loop()

    def call_api():
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": message}
            ]
        )
        # Nouveau SDK : accès via response.choices[0].message.content
        return response.choices[0].message.content

    return await loop.run_in_executor(None, call_api)
