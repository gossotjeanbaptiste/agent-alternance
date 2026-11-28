def fiche_lba(lien):
    """Vrai si le lien est une fiche La Bonne Alternance (là où se trouve le formulaire)."""
    lien = str(lien or "").strip()
    return lien.startswith("https://") and "labonnealternance" in lien
