import commun
import suivi_donnees


def modifier(n_ligne, entreprise, champs):
    """Modifie une ligne (après avoir vérifié que c'est bien la bonne entreprise). Renvoie (ok, message)."""
    if suivi_donnees.routines.en_cours():
        return False, "Une routine est en cours : attends qu'elle se termine pour modifier le tableau."
    s = suivi_donnees.Suivi(commun.chemin_tableau())
    row = next((r for r in s.rows() if r[0].row == n_ligne), None)
    if not row or str(s.get(row, "Entreprise")) != entreprise:
        return False, "Ligne introuvable (le tableau a changé) : recharge la page."
    for k, v in champs.items():
        s.set(row, k, v)
    s.mise_en_forme()
    try:
        s.enregistrer_sur()
    except PermissionError:
        return False, "Le tableau est ouvert dans Excel : ferme-le puis réessaie."
    return True, "Enregistré."
