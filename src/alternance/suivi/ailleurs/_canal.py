from suivi import ailleurs


def _canal(lu, statut):
    if statut == ailleurs.LBA:
        return ailleurs.C_LBA
    if statut == ailleurs.FORMULAIRE:
        return ailleurs.C_FORMULAIRE
    return ailleurs.CANAL.get(lu.plateforme, ailleurs.C_AUTRE)
