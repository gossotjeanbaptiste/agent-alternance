def _ville_saisie(ligne):
    """« Nom ; latitude ; longitude » saisi à la main, ou None."""
    morceaux = [m.strip() for m in ligne.split(";")]
    if len(morceaux) != 3 or not morceaux[0]:
        return None
    try:
        lat, lon = float(morceaux[1].replace(",", ".")), float(morceaux[2].replace(",", "."))
    except ValueError:
        return None
    if not (-90 <= lat <= 90 and -180 <= lon <= 180):
        return None
    return {"nom": morceaux[0], "lat": round(lat, 4), "lon": round(lon, 4)}
