# dashboard/streamlit_app.py
import streamlit as st
import pandas as pd
import sqlite3
from pathlib import Path

# Chemin relatif vers la DB du backend
DB = Path(__file__).parent.parent / "backend" / "app" / "chatbot.db"
st.set_page_config(page_title="Dashboard Chatbot", layout="wide")
st.title("Dashboard du Chatbot - Restaurant")

if not DB.exists():
    st.warning("Base de données introuvable. Lance le backend et produis des messages pour remplir la DB.")
else:
    conn = sqlite3.connect(DB)
    df = pd.read_sql_query("SELECT id, user_id, user_message, bot_reply, channel, created_at FROM conversations ORDER BY created_at DESC", conn)

    st.metric("Total messages", len(df))

    st.subheader("Top messages (exemples fréquents)")
    if not df.empty:
        top = df['user_message'].value_counts().head(10)
        st.table(top)
    else:
        st.write("Aucune conversation enregistrée pour le moment.")

    st.subheader("Dernières conversations")
    st.dataframe(df.head(200))

    conn.close()
