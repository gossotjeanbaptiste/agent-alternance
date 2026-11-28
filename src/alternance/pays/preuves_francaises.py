import re
import pays


def preuves_francaises(texte, lieu=""):
    """Preuves trouvées dans le texte des pages : ["code postal 69003", "téléphone français", …]."""
    from tableau import ville
    preuves = []
    cp = re.search(r"\b(\d{5})\b", lieu or "")
    if cp and re.search(rf"\b{cp.group(1)}\b", texte):
        preuves.append(f"code postal {cp.group(1)}")
    v = pays._ascii(ville(lieu))
    if len(v) >= 4 and v in pays._ascii(texte):
        preuves.append(f"ville {ville(lieu)}")
    if pays.TEL_FRANCE.search(texte):
        preuves.append("téléphone français")
    if pays.REGISTRE.search(texte):
        preuves.append("SIRET / RCS")
    return preuves
