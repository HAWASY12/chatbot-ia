# front-app.py
import streamlit as st
import requests

st.set_page_config(page_title="Chatbot Restaurant IA", layout="wide")
st.title("Chatbot Restaurant IA")

# Identifiant utilisateur temporaire
user_id = "guest"

# Historique de conversation
if "history" not in st.session_state:
    st.session_state.history = []

# Formulaire pour envoyer un message
with st.form(key="chat_form"):
    message = st.text_input("Votre message :", key="msg_input")
    send_button = st.form_submit_button("Envoyer")

    if send_button and message:
        try:
            # Envoi au backend FastAPI
            response = requests.post(
                "http://127.0.0.1:8000/chat",
                json={"user_id": user_id, "message": message, "channel": "web"}
            )
            if response.status_code == 200:
                bot_reply = response.json().get("reply")
                # Mise à jour de l'historique
                st.session_state.history.append(("Vous", message))
                st.session_state.history.append(("Bot", bot_reply))
            else:
                st.error(f"Erreur du backend : {response.status_code}")
        except requests.exceptions.RequestException:
            st.error("Impossible de joindre le backend.")

# Bouton pour rafraîchir la page et l'historique
if st.button("Rafraîchir l'historique"):
    st.experimental_rerun()

# Affichage de l'historique avec style bulles
for sender, text in st.session_state.history:
    if sender == "Vous":
        st.markdown(f"""
        <div style="text-align: right; background-color: #DCF8C6; padding: 8px; border-radius: 10px; margin: 5px 0;">
            <b>{sender}:</b> {text}
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div style="text-align: left; background-color: #F1F0F0; padding: 8px; border-radius: 10px; margin: 5px 0;">
            <b>{sender}:</b> {text}
        </div>
        """, unsafe_allow_html=True)
