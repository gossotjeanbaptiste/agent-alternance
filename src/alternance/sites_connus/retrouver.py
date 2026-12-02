import sites_connus


def retrouver(o, jours):
    """{"site", "email", "formulaire"} trouvés pour l'entreprise o lors d'une recherche de moins de jours jours,
    ou None (jamais fouillée, recherche trop ancienne, ou jours = 0)."""
    k = sites_connus.cle(o)
    if not k or jours <= 0:
        return None
    e = sites_connus.recents(sites_connus.lire(), jours).get(k)
    return {c: e.get(c) or "" for c in sites_connus.CHAMPS} if e else None
