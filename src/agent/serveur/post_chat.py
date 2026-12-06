import agent
import json
from agent import serveur


def post_chat(req_body):
    """Envoie une requête au modèle. Si le serveur lâche en cours de route (tour éteinte,
    connexion coupée), bascule une fois sur le serveur suivant et recommence."""
    for essai in range(2):
        corps = {**req_body, "model": agent.modele_actif()}  # après une bascule, le modèle du serveur suivant
        corps = agent.npu.adapter(corps) if agent.MOTEUR == "openvino" else corps
        req = serveur.urllib.request.Request(f"{agent.BASE_URL}/chat/completions", data=json.dumps(corps).encode(),
                                     headers={"Content-Type": "application/json"})
        try:
            with serveur.urllib.request.urlopen(req, timeout=900) as resp:
                return json.loads(resp.read())["choices"][0]["message"]
        except (serveur.urllib.error.URLError, ConnectionError, TimeoutError) as e:
            if essai:
                raise
            agent.say(f"⚠️ {agent.SERVEUR} ne répond plus ({e}) : bascule sur le serveur suivant")
            if agent.MOTEUR == "openvino":
                agent.npu.arreter()
            agent.ECARTES.append(agent.SERVEUR)       # les serveurs déjà lâchés ne sont pas réessayés
            agent.ensure_server(sauf=tuple(agent.ECARTES))
