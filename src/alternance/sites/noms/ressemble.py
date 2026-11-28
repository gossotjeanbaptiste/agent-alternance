import re
from sites import noms


def ressemble(nom, url):
    """Vrai si le nom de domaine correspond au nom de l'entreprise (lambert-morel.com ↔ Lambert Morel)."""
    dom = noms._racine(url)
    if not dom or any(a in dom for a in noms.ANNUAIRES):
        return False
    base = re.sub(r"[^a-z0-9]", "", dom.rsplit(".", 1)[0])
    mots = noms._mots(nom)
    colle = "".join(mots)
    if len(colle) >= 4 and colle in base:
        return True
    return bool(mots) and all(m in base for m in mots)
