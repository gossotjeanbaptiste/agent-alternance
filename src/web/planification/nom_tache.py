import planification


def nom_tache(routine, heure):
    return f"{planification.PREFIXE}{routine}_{heure.replace(':', '')}"
