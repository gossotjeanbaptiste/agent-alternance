import emplacements


def dossier():
    d = emplacements.dossier("rapports")
    d.mkdir(parents=True, exist_ok=True)
    return d
