import commun
import redaction


def _rediger(n_ligne, entreprise):
    """Rédige la lettre et / ou les réponses qui manquent pour la ligne n_ligne (verrou déjà pris). Renvoie (ok, message)."""
    import lettres
    import postuler
    import reponses
    s = redaction.Suivi(commun.chemin_tableau())
    row = next((r for r in s.rows() if r[0].row == n_ligne), None)
    if not row or str(s.get(row, "Entreprise")) != entreprise:
        return False, "Ligne introuvable (le tableau a changé) : recharge la page."
    statut, lien = s.get(row, "Statut"), (s.get(row, "Lien") or "").strip()
    if statut not in redaction.A_POSTULER or not lien:
        return False, "Seules les candidatures par formulaire (avec un lien pour postuler) sont concernées."
    lettre_connue = bool(lettres.lettres_et_signature()[0].get(lien))
    deja = reponses.lire()
    a_faire = redaction.manque(statut, lien, lettre_connue, deja)
    if not a_faire:
        return True, f"{entreprise} : rien ne manque."
    if "la lettre" in a_faire:
        postuler.ecrire_lettre(s, row)
    if "les réponses" in a_faire:
        postuler.reponses_de(s, row, deja)
    return True, f"{entreprise} : {' et '.join(a_faire)}, c'est écrit."
