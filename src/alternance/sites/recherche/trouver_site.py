import sites
import urllib.request
from sites import recherche


def trouver_site(nom, lieu=""):
    """Site officiel de l'entreprise (domaine deviné, sinon recherche web), ou ""."""
    site = sites.deviner_site(nom, lieu)
    if site or recherche.RECHERCHE["bloquee"]:
        return site
    for lien in recherche._resultats_web(nom, lieu) or []:
        if not (lien.startswith("http") and recherche.ressemble(nom, lien)):
            continue
        u = urllib.parse.urlparse(lien)
        racine = f"{u.scheme}://{u.netloc}"
        if recherche._racine_en_france(racine, lieu):
            return racine
    return ""
