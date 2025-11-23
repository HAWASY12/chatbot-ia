// web_widget/widget.js
const API_URL = "https://TON_DOMAINE_OU_LOCALHOST:8000/chat"; // <-- change ici

document.getElementById("hawa-open").addEventListener("click", () => {
  const box = document.getElementById("hawa-box");
  box.style.display = box.style.display === "none" ? "block" : "none";
});

document.getElementById("hawa-input").addEventListener("keypress", async (e) => {
  if (e.key === "Enter") {
    const text = e.target.value.trim();
    if (!text) return;
    addMessage("Vous", text);
    e.target.value = "";
    addMessage("Bot", "...");
    try {
      const resp = await fetch(API_URL, {
        method: "POST",
        headers: {"Content-Type":"application/json"},
        body: JSON.stringify({message: text, user_id: "web_user"})
      });
      if (!resp.ok) {
        replaceLastBotMessage("Erreur serveur.");
        return;
      }
      const data = await resp.json();
      replaceLastBotMessage(data.reply || "Pas de réponse.");
    } catch (err) {
      replaceLastBotMessage("Erreur de connexion.");
      console.error(err);
    }
  }
});

function addMessage(author, text){
  const cont = document.getElementById("hawa-messages");
  const el = document.createElement("div");
  el.style.marginBottom = "6px";
  el.innerHTML = `<strong>${author}:</strong> ${escapeHtml(text)}`;
  cont.appendChild(el);
  cont.scrollTop = cont.scrollHeight;
}

function replaceLastBotMessage(text){
  const cont = document.getElementById("hawa-messages");
  const children = cont.children;
  if (children.length > 0){
    children[children.length -1].innerHTML = `<strong>Bot:</strong> ${escapeHtml(text)}`;
  } else {
    addMessage("Bot", text);
  }
}

function escapeHtml(unsafe) {
    return unsafe
         .replaceAll("&", "&amp;")
         .replaceAll("<", "&lt;")
         .replaceAll(">", "&gt;")
         .replaceAll('"', "&quot;")
         .replaceAll("'", "&#039;");
}
