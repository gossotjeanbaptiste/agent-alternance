import readressage


def paires(s):
    """[(entreprise, adresse de remplacement, adresse(s) trouvée(s))] des candidatures du tableau s en « Brouillon »
    (ou encore « adresse à trouver ») avec une vraie adresse : leur brouillon peut encore être adressé à
    « (adresse à trouver) »."""
    res = []
    for r in s.rows():
        email = str(s.get(r, "Email") or "").strip()
        vraies = [a for a in readressage.adresses(email) if not readressage.est_a_trouver(a)]
        if s.get(r, "Statut") in ("Brouillon", "Brouillon (adresse à trouver)") and vraies:   # (fiche ✏️ : adresse
            # ajoutée sans changer le statut)
            ent = str(s.get(r, "Entreprise") or "")
            res.append((ent, readressage.adresse_a_trouver(ent), "; ".join(vraies)))
    return res
