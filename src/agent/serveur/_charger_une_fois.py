import agent
from agent import serveur


def _charger_une_fois(nom, base):
    """Instance du modèle sur le serveur distant : celle déjà chargée, sinon chargée maintenant."""
    c = {**agent.CONFIG, "modele": agent.modele_actif()}
    infos = agent._api(base, "GET", "/api/v1/models", timeout=15)
    m = next((x for x in infos.get("models", []) if x.get("key") == c["modele"]), {})
    instances = m.get("loaded_instances") or []
    if instances:
        return instances[0]["id"]
    agent.say(f"   Chargement de {c['modele']} sur {nom}...")
    t = serveur.time.time()
    r = agent._api(base, "POST", "/api/v1/models/load",
                   {"model": c["modele"], "context_length": int(c["contexte"])})
    agent.say(f"   Modèle chargé sur {nom} en {serveur.time.time() - t:.0f} s")
    return r.get("instance_id") or r.get("id") or c["modele"]
