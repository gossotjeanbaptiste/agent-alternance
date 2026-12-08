import annuaire


def proches(resultat, pts, km):
    """Établissements ouverts de l'entreprise à moins de km d'un point de départ (km None : sans limite) :
    [(établissement, distance en km, nom du point le plus proche)]. Sans point de départ : distance 0."""
    res = []
    for e in resultat.get("matching_etablissements") or [resultat.get("siege") or {}]:
        if e.get("etat_administratif", "A") != "A":
            continue
        try:   # coordonnées absentes ou masquées (« [NON-DIFFUSIBLE] ») : établissement ignoré
            ici = {"lat": float(e["latitude"]), "lon": float(e["longitude"])}
        except (KeyError, TypeError, ValueError):
            continue
        d, p = min((annuaire.sources._distance_km(ici, p), p["nom"]) for p in pts) if pts else (0, "")
        if km is None or d <= km:
            res.append((e, d, p))
    return res
