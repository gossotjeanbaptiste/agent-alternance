import sites
import urllib.request
from sites import recherche


def deviner_site(nom, lieu=""):
    """Essaie nom.fr / nom.com / nom-en-tirets.fr… ; garde le premier qui répond sans rediriger
    ailleurs et dont la page cite bien l'entreprise (et sa ville si le nom est court, donc ambigu).
    Un grand groupe achète les variantes de son nom, garées sur des serveurs qui ne répondent jamais : attente
    courte, et un serveur resté muet n'est plus essayé pour les variantes suivantes (sinon 24 s par variante)."""
    muets = set()
    for base in recherche._bases(nom):
        for ext in ("fr", "com", "eu", "net"):
            ip = recherche._ip(f"{base}.{ext}")
            if not ip or ip in muets:
                continue
            try:
                page, final = sites._lire(f"https://{base}.{ext}", 300_000, timeout=recherche.ATTENTE_DEVINE_S)
            except Exception as e:
                if isinstance(getattr(e, "reason", e), TimeoutError):
                    muets.add(ip)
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
