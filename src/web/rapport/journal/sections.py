from rapport import journal


def sections(texte):
    """Découpe un journal en blocs (une routine par bloc ; le premier bloc = ce qui précède)."""
    blocs, courant = [], []
    for ligne in texte.splitlines():
        ligne = journal.HEURE.sub("", ligne).strip()
        if ligne.startswith("=====") and courant:
            blocs.append(courant)
            courant = []
        if ligne:
            courant.append(ligne)
    if courant:
        blocs.append(courant)
    return blocs
