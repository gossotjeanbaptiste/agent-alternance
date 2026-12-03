import annuaire


def departements(pts, km):
    """Codes des départements touchés par les disques de rayon km autour des points de départ (une commune
    cherchée à chaque point d'échantillon ; un point à l'étranger ou une erreur ne donne rien)."""
    codes = set()
    for p in pts:
        for lat, lon in annuaire.autour(p, km):
            try:
                communes = annuaire.lire_json(annuaire.URL_COMMUNES, {"lat": lat, "lon": lon,
                                                                      "fields": "codeDepartement", "format": "json"})
            except Exception:
                continue
            codes |= {c["codeDepartement"] for c in communes or [] if c.get("codeDepartement")}
    return sorted(codes)
