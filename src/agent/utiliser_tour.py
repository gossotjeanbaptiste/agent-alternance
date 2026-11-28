import agent


def utiliser_tour(config=None):
    """Vrai si un deuxième PC (la tour) fait tourner l'IA. Réglage « utiliser_tour » ; s'il est absent
    (anciennes configs), déduit de la liste des serveurs (un serveur autre que « ce PC »)."""
    c = agent.CONFIG if config is None else config
    if "utiliser_tour" in c:
        return bool(c["utiliser_tour"])
    return any(s.get("url") != "local" for s in c.get("serveurs") or [])
