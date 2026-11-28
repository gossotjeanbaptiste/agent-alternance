import routines


def fichier_du_journal(nom, prefixe=""):
    """Chemin sûr d'un fichier de logs/ (refuse tout ce qui sort du dossier)."""
    f = (routines.LOGS / nom).resolve()
    if f.parent != routines.LOGS.resolve() or not f.name.startswith(prefixe) or not f.exists():
        return None
    return f
