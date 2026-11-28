import pays
import sites


def _racine_en_france(racine, lieu):
    """Site trouvé par la recherche : gardé s'il est en France (extension, sinon preuve dans le site)."""
    if not sites.verifier_france() or pays.pays_de_l_extension(racine) == "France":
        return True
    if pays.pays_de_l_extension(racine):    # .lu, .be, .us… : écarté sans le lire
        return False
    try:                                     # .com, .net… : preuve française cherchée dans le site
        page, final = sites._lire(racine, 300_000)
    except Exception:
        return False
    return sites.site_en_france(final, lieu, [page])[0]
