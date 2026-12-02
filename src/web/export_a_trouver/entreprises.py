import export_a_trouver


def entreprises():
    """(fiches des candidatures « adresse à trouver » dans l'ordre du tableau, message d'erreur ou None) ; la lettre
    vient du brouillon (lecture de la messagerie, mise en cache comme pour la page À postuler)."""
    import lettres
    import suivi_donnees
    lignes = [l for l in suivi_donnees.lire() if l.get("Statut") == export_a_trouver.ADRESSE_A_TROUVER]
    erreur = lettres.ajouter_lettres(lignes) if lignes else None
    return [export_a_trouver.fiche(l) for l in lignes], erreur
