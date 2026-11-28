import maj_tableau


def _traiter_ligne(s, row, messagerie, stats):
    """Une ligne du tableau selon son statut. Vrai s'il faut enregistrer le tableau après elle."""
    i = maj_tableau._infos_ligne(s, row, messagerie)
    statut = i["statut"]
    # ---------- candidature en brouillon (avec adresse)
    if statut in ("Brouillon", "Brouillon (adresse à trouver)") and i["a_adresse"]:
        return maj_tableau._brouillon_avec_adresse(s, row, i, stats)
    # ---------- candidature sans adresse / à faire sur La Bonne Alternance
    if statut in ("Brouillon (adresse à trouver)", "Brouillon", *maj_tableau.A_POSTULER):
        return maj_tableau._sans_adresse(s, row, stats)
    # ---------- relance en brouillon
    if statut in ("Relance en brouillon", "Relance programmée"):
        return maj_tableau._relance(s, row, i, messagerie["programmes"], stats)
    # ---------- réponse à lire
    if statut == "Réponse à lire":
        return maj_tableau._reponse_a_lire(s, row, stats)
    return False
