import lmagent


def preparer_sortie(args):
    """Choisit où va la sortie quand l'exe tourne sans console, et la met en UTF-8."""
    if not lmagent.sans_console():
        lmagent.sortie_utf8()
        return
    from datetime import datetime
    quand = f"{datetime.now():%Y%m%d_%H%M%S}"
    if any(o in args for o in lmagent.INTERACTIFS):
        lmagent.ouvrir_console()
    elif "--routine" in args:   # routine planifiée : visible dans l'historique de la page Routines
        lmagent.sortie_vers_fichier(f"web_{quand}_{lmagent._valeur(args, '--routine', 'routine')}_planifiee")
    else:
        lmagent.sortie_vers_fichier(f"interface_{quand}")
        import os
        os.environ.pop("LMAGENT_SORTIE", None)   # chaque routine lancée par l'interface reçoit son propre fichier
