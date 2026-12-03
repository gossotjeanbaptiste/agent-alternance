import routines


def lancer_suivante():
    """Si aucune routine ne tourne (ni lancée ici, ni programmée), lance la première de la file d'attente.
    Renvoie son nom, ou None (file vide, ou une routine tourne encore)."""
    with routines.VERROU_FILE:
        if not routines.FILE or routines.en_cours():
            return None
        r = routines.FILE.pop(0)
    routines.lancer(r["nom"], r["essai"], r["fois"], r["depuis"])
    return r["nom"]
