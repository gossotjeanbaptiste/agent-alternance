import avancement


def etape(texte, detail="", k=None, n=None):
    """Étape en cours d'un passage ; k / n : entreprise k sur n (None : pas de compteur)."""
    avancement._maj(etape=texte, detail=str(detail or ""), k=k, n=n)
