import emplacements


def dossier(nom):
    """Sous-dossier personnel : logs, linkedin, pieces_jointes, workspace, corbeille, taches."""
    return emplacements.BASE / nom
