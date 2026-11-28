import formulaire_lba


def lien_connu(url, liens):
    """Le lien enregistré (parmi liens) qui désigne la même fiche que url ; None si aucun ou si plusieurs différents."""
    cle = formulaire_lba.cle_fiche(url)
    trouves = {l for l in liens if cle and formulaire_lba.cle_fiche(l) == cle}
    return trouves.pop() if len(trouves) == 1 else None
