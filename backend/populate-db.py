# backend/populate_db.py

from app.db.database import init_db
from app.db.models import save_conversation, get_stats

# 1. Initialiser la DB (crée la table si elle n'existe pas)
init_db()
print("Database initialized ✅")

# 2. Ajouter des messages de test
messages = [
    {"user_id": "user1", "user_message": "Bonjour", "bot_reply": "Bonjour ! Comment puis-je vous aider aujourd'hui ?"},
    {"user_id": "user2", "user_message": "Salut", "bot_reply": "Salut ! Que puis-je faire pour vous ?"},
    {"user_id": "user3", "user_message": "Comment ça va ?", "bot_reply": "Je vais bien, merci ! Et vous ?"}
]

for msg in messages:
    save_conversation(msg["user_id"], msg["user_message"], msg["bot_reply"])

print("Messages de test ajoutés ✅")

# 3. Afficher les stats pour vérifier
stats = get_stats()
print("Stats de la DB :", stats)
# backend/populate_db.py

from app.db.database import init_db
from app.db.models import save_conversation, get_stats

# 1. Initialiser la DB (crée la table si elle n'existe pas)
init_db()
print("Database initialized ✅")

# 2. Ajouter des messages de test
messages = [
    {"user_id": "user1", "user_message": "Bonjour", "bot_reply": "Bonjour ! Comment puis-je vous aider aujourd'hui ?"},
    {"user_id": "user2", "user_message": "Salut", "bot_reply": "Salut ! Que puis-je faire pour vous ?"},
    {"user_id": "user3", "user_message": "Comment ça va ?", "bot_reply": "Je vais bien, merci ! Et vous ?"}
]

for msg in messages:
    save_conversation(msg["user_id"], msg["user_message"], msg["bot_reply"])

print("Messages de test ajoutés ✅")

# 3. Afficher les stats pour vérifier
stats = get_stats()
print("Stats de la DB :", stats)
