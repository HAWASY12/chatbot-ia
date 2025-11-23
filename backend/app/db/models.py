# backend/app/db/models.py
from .database import get_conn

def save_conversation(user_id, user_message, bot_reply, channel="web"):
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO conversations (user_id, user_message, bot_reply, channel) VALUES (?, ?, ?, ?)",
        (user_id, user_message, bot_reply, channel)
    )
    conn.commit()
    conn.close()

def get_stats():
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM conversations")
    total = cursor.fetchone()[0] or 0
    cursor.execute("""
        SELECT user_message, COUNT(*) as cnt
        FROM conversations
        GROUP BY user_message
        ORDER BY cnt DESC
        LIMIT 10
    """)
    top = cursor.fetchall()
    conn.close()
    # formatage simple pour JSON
    top_list = [{"message": row[0], "count": row[1]} for row in top]
    return {"total_messages": total, "top_messages": top_list}
