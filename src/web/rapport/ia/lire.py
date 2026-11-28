from rapport import ia


def lire(nom):
    """Texte d'un rapport enregistré (nom vérifié : rien en dehors du dossier), ou ""."""
    if not nom:
        return ""
    f = (ia.dossier() / nom).resolve()
    if f.parent != ia.dossier().resolve() or not f.name.startswith("rapport_") or f.suffix != ".md" or not f.is_file():
        return ""
    return ia.nettoyer(f.read_text(encoding="utf-8", errors="replace"))   # rapports d'avant aussi
