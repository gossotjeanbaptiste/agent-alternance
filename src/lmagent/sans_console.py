import sys


def sans_console():
    """Vrai dans l'exe installé (compilé sans fenêtre de console) quand rien ne récupère sa sortie."""
    return sys.stdout is None or sys.stderr is None
