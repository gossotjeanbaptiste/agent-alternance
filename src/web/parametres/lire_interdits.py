import commun


def lire_interdits():
    """Texte du « contre-prompt » (alternance/donnees/interdits.md), ou le modèle s'il n'existe pas encore."""
    import emplacements
    for f in (commun.INTERDITS, emplacements.modeles() / "interdits.example.md"):
        if f.exists():
            return f.read_text(encoding="utf-8")
    return ""
