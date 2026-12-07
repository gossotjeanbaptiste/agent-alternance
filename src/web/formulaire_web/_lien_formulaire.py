import formulaire_web


def _lien_formulaire(s, n_ligne, entreprise):
    """Lien du formulaire de la ligne n_ligne du tableau s (La Bonne Alternance ou site de l'entreprise) :
    (lien, site, None) — site vrai pour le formulaire du site —, ou (None, False, message pour la page)."""
    row = next((r for r in s.rows() if r[0].row == n_ligne), None)
    if not row or str(s.get(row, "Entreprise")) != entreprise:
        return None, False, "Ligne introuvable (le tableau a changé) : recharge la page."
    lien = str(s.get(row, "Lien") or "").strip()
    statut = s.get(row, "Statut")
    if statut not in (formulaire_web.LBA, formulaire_web.FORMULAIRE) or not lien.startswith("http"):
        return None, False, "Seules les candidatures par formulaire (La Bonne Alternance ou site, avec un lien) sont concernées."
    return lien, statut == formulaire_web.FORMULAIRE, None
