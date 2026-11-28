import rapport


def disques(r, statuts=None):
    """Les trois graphiques en disque de la page : envois par canal, par source, réponses reçues."""
    t = r["t"]
    return {"canal": rapport.disque(t["par_canal"]), "source": rapport.disque(t["par_source"]), "reponses": rapport.disque(t["par_reponse"], couleurs=statuts)}
