import commun
import vers_lba


def passer_par_lba(n_ligne, entreprise):
    """Repasse la candidature par le formulaire La Bonne Alternance et fait écrire ce qui manque. Renvoie (ok, message)."""
    import lettres
    import redaction
    import reponses
    import suivi_donnees
    from mails import adresse_a_trouver
    s = vers_lba.Suivi(commun.chemin_tableau())
    row, erreur = vers_lba._ligne_a_trouver(s, n_ligne, entreprise)
    if erreur:
        return False, erreur
    lien, champs = str(s.get(row, "Lien") or "").strip(), {}
    if not vers_lba.fiche_lba(lien):
        lien, champs = vers_lba._chercher_fiche(s, row, entreprise)
        if not lien:
            return False, f"{entreprise} : {champs}. Cherche plutôt son adresse de contact."
    lettre = vers_lba._lettre_du_brouillon(entreprise)
    if lettre:
        reponses.enregistrer_lettre(lien, lettre)
    ok, message = suivi_donnees.modifier(n_ligne, entreprise, {**champs, "Statut": vers_lba.LBA})
    if not ok:
        return False, message
    morceaux = [f"{entreprise} : repassée par La Bonne Alternance"
                + (" (lettre du brouillon gardée)" if lettre else "")]
    if lettre:      # la lettre est à l'abri dans reponses_lba.json : le brouillon sans adresse ne sert plus
        morceaux.append(lettres.supprimer_brouillons(adresse_a_trouver(entreprise)))
    lettres.CACHE["quand"] = 0
    ok_ecrit, ecrit = redaction.ecrire_ce_qui_manque(n_ligne, entreprise)
    morceaux.append(ecrit if ok_ecrit else f"{ecrit} (clique « ✍️ Écrire ce qui manque » plus tard)")
    return True, " ".join(m for m in morceaux if m)
