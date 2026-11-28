import commun


def chemin_tableau():
    """Tableau de suivi : le chemin indiqué dans la config, sinon suivi_alternance.xlsx du dossier de données."""
    c = (commun.CFG.get("tableau_suivi") or "").strip()
    return commun.P(c) if c else commun.donnees.chemin("suivi_alternance.xlsx")
