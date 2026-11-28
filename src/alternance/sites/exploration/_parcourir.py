import reglages
import sites
import urllib.parse
from sites import exploration


def _parcourir(accueil, site_final, pages_max):
    """Pages de contact du site (liens, puis adresses classiques) : (pages lues, adresses trouvées, formulaire)."""
    dom = exploration._racine(site_final)
    lues, trouvees, formulaire = [accueil], exploration._adresses(accueil, dom), ""
    a_voir = exploration._liens_contact(accueil, site_final) + [urllib.parse.urljoin(site_final, p) for p in exploration.PAGES_CLASSIQUES]
    vues = {site_final}
    for url in a_voir:
        if len(vues) > (pages_max or int(reglages.valeur("sites.pages_max"))):
            break
        if url in vues:
            continue
        vues.add(url)
        try:
            page, _ = sites._lire(url)
        except Exception:
            continue
        lues.append(page)
        trouvees += exploration._adresses(page, dom)
        if not formulaire and exploration._a_un_formulaire(page):
            formulaire = url.split("?")[0]
    if not formulaire and exploration._a_un_formulaire(accueil):
        formulaire = site_final
    return lues, trouvees, formulaire
