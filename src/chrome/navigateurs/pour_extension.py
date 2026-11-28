from chrome import navigateurs


def pour_extension():
    """Clé du navigateur où installer l'extension LMAgent, Chrome absent : celui par défaut s'il est bâti sur
    Chromium, sinon le premier trouvé ; None s'il n'y en a aucun."""
    candidats = [n["cle"] for n in navigateurs.installes() if n["prerempli"] and n["cle"] != navigateurs.DEFAUT]
    return candidats[0] if candidats else None
