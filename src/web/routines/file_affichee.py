import routines


def file_affichee():
    """La file d'attente pour la page Routines : [{"position", "nom"}] (nom lisible : « Recherche ×2 (essai) »)."""
    with routines.VERROU_FILE:
        attente = list(routines.FILE)
    return [{"position": k, "nom": routines.libelle(routines.NOMS.get(r["nom"], r["nom"]), r["essai"], r["fois"], r["depuis"])}
            for k, r in enumerate(attente, 1)]
