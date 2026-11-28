from rapport import ia


def enregistres(n=20):
    """Noms des rapports déjà rédigés, du plus récent au plus ancien."""
    return [d["nom"] for d in ia.liste(n)]
