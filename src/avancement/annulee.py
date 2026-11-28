import avancement


def annulee():
    """Routine arrêtée de force depuis l'interface (ses processus n'ont pas pu le noter eux-mêmes)."""
    avancement._maj(fini=True, code=-1, etape="Annulée", detail="", k=None, n=None)
