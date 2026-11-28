import re
from sites import noms


def _repere_lieu(lieu):
    """(code postal, ville) tirés d'une adresse « 12 rue X 69000 Lyon »."""
    cp = re.search(r"\b(\d{5})\b", lieu or "")
    ville = re.sub(r"\d{5}|cedex", " ", (lieu or "").split(",")[-1], flags=re.I)
    if cp:
        ville = (lieu or "")[cp.end():] or ville
    return (cp.group(1) if cp else ""), noms._norm(ville).replace(" ", "")
