import sites
import urllib.request
from sites import recherche


def deviner_site(nom, lieu=""):
    """Essaie nom.fr / nom.com / nom-en-tirets.fr… ; garde le premier qui répond sans rediriger
    ailleurs et dont la page cite bien l'entreprise (et sa ville si le nom est court, donc ambigu)."""
    for base in recherche._bases(nom):
        for ext in ("fr", "com", "eu", "net"):
            url = f"https://{base}.{ext}"
            try:
                page, final = sites._lire(url, 300_000)
            except Exception:
                continue
            if recherche._racine(final) != f"{base}.{ext}":  # redirigé vers un autre site : pas le bon
                continue
            if not recherche._page_cite_l_entreprise(page, nom, lieu):
                continue
            if not sites.site_en_france(final, lieu, [page])[0]:   # même nom, mais entreprise d'un autre pays
                continue
            u = urllib.parse.urlparse(final)
            return f"{u.scheme}://{u.netloc}"
    return ""
