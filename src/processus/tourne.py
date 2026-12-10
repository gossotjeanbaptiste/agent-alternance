import processus


def tourne(nom):
    """Vrai si un programme de ce nom (ex. « OUTLOOK.EXE », majuscules indifférentes) tourne."""
    nom = nom.lower()
    return any(n.lower() == nom for _, n in processus.programmes())
