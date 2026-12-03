import annuaire


def points():
    """Points de départ {nom, lat, lon} (réglage « annuaire.points ») ; sinon la ville de référence de
    La Bonne Alternance. Les points sans coordonnées sont ignorés."""
    valides = lambda p: isinstance(p, dict) and p.get("lat") and p.get("lon")  # noqa: E731
    pts = [p for p in annuaire.reglages.valeur("annuaire.points") or [] if valides(p)]
    if not pts and valides(annuaire.reglages.valeur("la_bonne_alternance.centre")):
        pts = [annuaire.reglages.valeur("la_bonne_alternance.centre")]
    return [{"nom": p.get("nom") or "point de départ", "lat": float(p["lat"]), "lon": float(p["lon"])} for p in pts]
