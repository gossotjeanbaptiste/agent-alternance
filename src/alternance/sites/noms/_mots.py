from sites import noms


def _mots(nom):
    """Mots qui distinguent l'entreprise (sans « SARL », « France », « Services »…)."""
    mots = [m for m in noms._mots_nom(nom) if m not in noms.FORMES]
    return [m for m in mots if len(m) >= 3] or [m for m in mots if len(m) >= 2]
