import vers_lba


def _ligne_a_trouver(s, n_ligne, entreprise):
    """La ligne n_ligne du tableau s, si c'est bien cette entreprise en « adresse à trouver » : (row, None) ;
    sinon (None, message pour la page)."""
    row = next((r for r in s.rows() if r[0].row == n_ligne), None)
    if not row or str(s.get(row, "Entreprise")) != entreprise:
        return None, "Ligne introuvable (le tableau a changé) : recharge la page."
    if s.get(row, "Statut") != vers_lba.ADRESSE_A_TROUVER:
        return None, "Seules les candidatures « adresse à trouver » sont concernées."
    return row, None
