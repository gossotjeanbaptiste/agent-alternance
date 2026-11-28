def _site(adresse):
    adresse = str(adresse or "").strip()
    if adresse and not adresse.lower().startswith(("http://", "https://")):
        adresse = "https://" + adresse
    return adresse
