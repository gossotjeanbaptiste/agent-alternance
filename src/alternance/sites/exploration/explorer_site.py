import pays
import sites
from sites import exploration


def explorer_site(site, pages_max=None, lieu=""):
    """{"site", "email", "formulaire", "ecarte"} : la meilleure adresse trouvée et la page du formulaire de contact.
    Site d'une entreprise hors de France : rien n'est gardé, "ecarte" donne la raison."""
    res = {"site": site, "email": "", "formulaire": "", "ecarte": ""}
    if not site:
        return res
    site = site if site.startswith("http") else "https://" + site
    try:
        accueil, site_final = sites._lire(site)
    except Exception:
        return res
    res["site"] = site_final
    if sites.verifier_france() and pays.pays_de_l_extension(site_final) not in ("", "France"):
        return {**res, "site": "", "ecarte": pays.verdict(site_final, [], lieu)[1] + f" : {site_final}"}
    lues, trouvees, res["formulaire"] = exploration._parcourir(accueil, site_final, pages_max)
    en_france, raison = sites.site_en_france(site_final, lieu, lues)
    if not en_france:   # entreprise d'un autre pays : ni son adresse ni son formulaire
        return {"site": "", "email": "", "formulaire": "", "ecarte": f"{raison} : {site_final}"}
    if trouvees:
        # on préfère recrutement@ / rh@ / jobs@ / contact@, puis l'adresse du domaine de l'entreprise
        trouvees.sort(key=lambda m: (next((i for i, g in enumerate(exploration.PREFERES) if m.startswith(g)), 9),
                                     exploration.domaine(m) in exploration.GRAND_PUBLIC))
        res["email"] = trouvees[0]
    return res
