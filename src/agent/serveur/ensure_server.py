import agent
import sys


def ensure_server(sauf=()):
    """Premier niveau de ce PC qui marche (dans l'ordre du réglage ordre_ce_pc), sauf ceux déjà lâchés."""
    for niveau, nom in agent.niveaux_locaux():
        if nom in sauf:
            continue
        url = agent.demarrer_local(niveau)
        if url:
            agent.BASE_URL, agent.SERVEUR = url, nom
            agent.say(f"🧠 Modèle utilisé : {agent.SERVEUR} ({agent.BASE_URL})")
            return
    agent.say("❌ Aucun moyen de faire tourner le modèle sur ce PC. Ouvre LM Studio ou lance : lms server start")
    sys.exit(1)
