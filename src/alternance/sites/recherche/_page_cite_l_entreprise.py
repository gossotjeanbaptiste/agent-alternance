import re
from sites import recherche


def _page_cite_l_entreprise(page, nom, lieu):
    """La page cite le nom (et la ville ou le code postal si le nom est court, donc ambigu)."""
    utiles = recherche._mots(nom)
    texte = recherche._norm(re.sub(r"<[^>]+>", " ", page)).replace(" ", "")
    if not all(m in texte for m in utiles):
        return False
    if len("".join(utiles)) < 6:  # nom court : on vérifie aussi la ville ou le code postal
        cp, ville = recherche._repere_lieu(lieu)
        return bool((cp and cp in texte) or (len(ville) >= 3 and ville in texte))
    return True
