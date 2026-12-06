import agent
import sys
from agent import serveur


def ensure_server(sauf=()):
    """Choisit le serveur : LMSTUDIO_URL s'il est défini, sinon la liste « serveurs » de config.json
    dans l'ordre (la tour d'abord), et ce PC en dernier recours."""
    for s in serveur._serveurs_a_essayer():
        if s["nom"] in sauf:
            continue
        agent.MODELE_SERVEUR = s.get("modele")
        if s["url"] == "local":
            url = agent.demarrer_local(s["niveau"])
        else:
            agent.MOTEUR = "lmstudio"
            url = serveur._serveur_distant(s)
        if url:
            agent.BASE_URL, agent.SERVEUR = url, s["nom"]
            agent.say(f"🧠 Modèle utilisé : {agent.SERVEUR} ({agent.BASE_URL})")
            return
    agent.say("❌ Aucun serveur LM Studio disponible (ni la tour, ni ce PC).")
    sys.exit(1)
