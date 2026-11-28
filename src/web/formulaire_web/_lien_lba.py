import formulaire_web


def _lien_lba(s, n_ligne, entreprise):
    """Lien La Bonne Alternance de la ligne n_ligne du tableau s : (lien, None), ou (None, message pour la page)."""
    row = next((r for r in s.rows() if r[0].row == n_ligne), None)
    if not row or str(s.get(row, "Entreprise")) != entreprise:
        return None, "Ligne introuvable (le tableau a changé) : recharge la page."
    lien = str(s.get(row, "Lien") or "").strip()
    if s.get(row, "Statut") != formulaire_web.LBA or not lien.startswith("http"):
        return None, "Seules les candidatures par le formulaire La Bonne Alternance (avec un lien) sont concernées."
    return lien, None
