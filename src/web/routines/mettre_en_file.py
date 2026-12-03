import routines


def mettre_en_file(nom, essai=False, fois=1, depuis=None):
    """Met la routine en attente (elle démarrera après celles déjà en file). Renvoie sa position (1 = la prochaine),
    ou 0 si la file est pleine."""
    with routines.VERROU_FILE:
        if len(routines.FILE) >= routines.FILE_MAX:
            return 0
        routines.FILE.append({"nom": nom, "essai": bool(essai), "fois": fois, "depuis": depuis})
        return len(routines.FILE)
