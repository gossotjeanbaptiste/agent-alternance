import emplacements


def nettoyer(ident):
    """Fin de boucle : supprime un fichier d'état resté là (dernier passage arrêté de force)."""
    (emplacements.dossier("taches") / f"boucle_{ident}.json").unlink(missing_ok=True)
