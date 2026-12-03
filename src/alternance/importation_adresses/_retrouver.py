import importation_adresses


def _retrouver(s, t):
    """Ligne du tableau s pour l'adresse trouvée t : (row, None), ou (None, raison du refus). Par son numéro (même
    entreprise exigée si le fichier la nomme), sinon la seule candidature « adresse à trouver » de ce nom."""
    norm = importation_adresses.tableau.norm     # comme les doublons : « Pixelo SAS » = « Pixelo »
    a_trouver = importation_adresses.tableau.ADRESSE_A_TROUVER
    nom = norm(t["entreprise"])
    if t["ligne"] is not None:
        row = next((r for r in s.rows() if r[0].row == t["ligne"]), None)
        if row is None:
            return None, "ligne absente du tableau"
        if nom and norm(s.get(row, "Entreprise")) != nom:
            return None, f"la ligne est « {s.get(row, 'Entreprise')} » dans le tableau"
    else:
        if not nom:
            return None, "ni numéro de ligne ni entreprise"
        memes = [r for r in s.rows() if norm(s.get(r, "Entreprise")) == nom and s.get(r, "Statut") == a_trouver]
        if len(memes) != 1:
            return None, "pas de numéro de ligne, et " + ("aucune" if not memes else "plusieurs") + \
                " candidature(s) « adresse à trouver » de ce nom"
        row = memes[0]
    if s.get(row, "Statut") != a_trouver:
        return None, f"n'est plus « adresse à trouver » (statut : {s.get(row, 'Statut')})"
    return row, None
