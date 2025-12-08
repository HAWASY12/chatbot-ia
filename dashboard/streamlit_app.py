# dashboard/streamlit_chat.py
import streamlit as st
import requests

st.title("Chatbot IA - Restaurant")

if "messages" not in st.session_state:
    st.session_state.messages = []

user_input = st.text_input("Vous :", "")

if st.button("Envoyer") and user_input.strip() != "":
    # Appel au backend FastAPI
    try:
        response = requests.post(
            "http://127.0.0.1:8000/chat",
            json={"message": user_input, "user_id": "guest", "channel": "web"}
        )
        if response.status_code == 200:
            reply = response.json()["reply"]
        else:
            reply = f"Erreur {response.status_code}"
    except Exception as e:
        reply = f"Erreur: {e}"

    # Stockage dans la session
    st.session_state.messages.append(("Vous", user_input))
    st.session_state.messages.append(("Bot", reply))

# Affichage des messages
for sender, message in st.session_state.messages:
    st.markdown(f"**{sender}** : {message}")
