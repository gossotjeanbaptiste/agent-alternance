import commun
import redaction


def _regenerer(n_ligne, entreprise):
    """Nouveau brouillon pour la ligne n_ligne (verrou déjà pris) : lettre réécrite par le modèle, déposée comme le
    fait la routine (vraie adresse, sinon « Entreprise (adresse à trouver) »). Rien n'est envoyé. Renvoie (ok, message)."""
    import lettres
    import postuler
    import reponses
    from candidatures import rediger_candidature
    from mails import adresses, destinataire_a_trouver, texte_vers_html
    from messagerie import nom_messagerie, ouvrir
    s = redaction.Suivi(commun.chemin_tableau())
    row = next((r for r in s.rows() if r[0].row == n_ligne), None)
    if not row or str(s.get(row, "Entreprise")) != entreprise:
        return False, "Ligne introuvable (le tableau a changé) : recharge la page."
    if s.get(row, "Statut") not in redaction.STATUTS_BROUILLON:
        return False, "Seules les candidatures par mail (brouillon) peuvent avoir un nouveau brouillon."
    if lettres._outlook_ferme():
        return False, f"Ouvre d'abord {nom_messagerie()} (l'Outlook classique est fermé), puis réessaie."
    mails = adresses(s.get(row, "Email"))
    a = "; ".join(mails) or destinataire_a_trouver(entreprise)
    ol = ouvrir()
    if set(adresses(a)) & {str(x).lower() for x in ol.destinataires_brouillons()}:
        return False, f"{entreprise} : un brouillon existe déjà dans {nom_messagerie()} (recharge la page)."
    postuler.preparer_modele()
    o = {"entreprise": entreprise, "poste": s.get(row, "Poste"), "lieu": s.get(row, "Lieu"),
         "contact": s.get(row, "Contact") or "", "email": mails[0] if mails else "",
         "infos": reponses.infos_du_tableau(s.get(row, "Notes"))}
    objet, corps = rediger_candidature(o)
    ol.brouillon(a, objet, texte_vers_html(corps), pieces=commun.pieces_jointes())
    return True, f"{entreprise} : nouveau brouillon déposé dans {nom_messagerie()}, relis-le avant de l'envoyer."
