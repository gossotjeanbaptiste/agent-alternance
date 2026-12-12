import agent
import json
from agent import serveur


def post_chat(req_body):
    """Envoie une requête au modèle. Réponse perdue alors que le serveur répond encore (PC mis en veille pendant la
    rédaction) : on lui redemande une fois ; serveur qui lâche (tour éteinte, connexion coupée) : bascule une fois sur
    le serveur suivant et recommence."""
    redemande = bascule = False
    while True:
        corps = {**req_body, "model": agent.modele_actif()}  # après une bascule, le modèle du serveur suivant
        corps = agent.npu.adapter(corps) if agent.MOTEUR == "openvino" else corps
        req = serveur.urllib.request.Request(f"{agent.BASE_URL}/chat/completions", data=json.dumps(corps).encode(),
                                     headers={"Content-Type": "application/json"})
        try:
            with serveur.ouvrir_surveille(req, timeout=serveur.DELAI_REPONSE_S) as resp:
                return json.loads(resp.read())["choices"][0]["message"]
        except (serveur.urllib.error.URLError, ConnectionError, TimeoutError) as e:
            # refus du serveur (HTTPError : 400 requête trop longue…) : il a répondu, rien n'est perdu
            if not redemande and not isinstance(e, serveur.urllib.error.HTTPError) and agent._reachable(agent.BASE_URL):
                redemande = True
                agent.say(f"🔌 Réponse de {agent.SERVEUR} perdue ({e}) — le PC s'est peut-être mis en veille : "
                          "on lui redemande")
                continue
            if bascule:
                raise
            bascule = True
            agent.say(f"⚠️ {agent.SERVEUR} ne répond plus ({e}) : bascule sur le serveur suivant")
            if agent.MOTEUR == "openvino":
                agent.npu.arreter()
            agent.ECARTES.append(agent.SERVEUR)       # les serveurs déjà lâchés ne sont pas réessayés
            agent.ensure_server(sauf=tuple(agent.ECARTES))
