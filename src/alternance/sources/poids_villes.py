import sources


def poids_villes(c):
    """Poids de chaque ville (entre poids_min et 1) :
    - 1 pour le centre et les villes prioritaires (même poids que le centre) ;
    - sinon il baisse avec la distance au centre : divisé par 2 tous les « demi_distance_km » ;
    - un "poids" écrit à la main sur une ville dans la config passe avant tout."""
    centre = c.get("centre")
    prio = {sources._sans_accents(n) for n in c.get("villes_prioritaires", [])}
    demi = float(c.get("demi_distance_km", 30))
    mini = float(c.get("poids_min", 0.05))
    res = {}
    for v in c["villes"]:
        if "poids" in v:
            p = float(v["poids"])
        elif not centre or sources._sans_accents(v["nom"]) in prio or sources._sans_accents(v["nom"]) == sources._sans_accents(centre["nom"]):
            p = 1.0
        else:
            p = max(mini, 0.5 ** (sources._distance_km(v, centre) / demi))
        res[v["nom"]] = round(p, 3)
    return res
