import commun
import suivi_donnees


def ajouter(d):
    """Ajoute une candidature saisie dans la page Suivi. d : champs du formulaire + "Statut", "Date envoi"
    (AAAA-MM-JJ, facultative) et "forcer" (ajouter même si l'entreprise semble déjà dans le tableau).
    Renvoie (ok, message, doublon)."""
    from tableau import deja_contactee
    vals, statut, envoi, erreur = suivi_donnees._valider_ajout(d)
    if erreur:
        return False, erreur, False
    if suivi_donnees.routines.en_cours():
        return False, "Une routine est en cours : attends qu'elle se termine pour modifier le tableau.", False
    s = suivi_donnees.Suivi(commun.chemin_tableau())
    o = {"entreprise": vals["Entreprise"], "lieu": vals["Lieu"], "email": vals["Email"]}
    if not d.get("forcer") and deja_contactee(o, *s.deja_vus()):
        return False, (f"{vals['Entreprise']} semble déjà dans le tableau (même nom dans la même ville, ou même "
                       "adresse mail)."), True
    s.add(**suivi_donnees._nouvelle_ligne(vals, statut, envoi))
    s.mise_en_forme()
    try:
        s.enregistrer_sur()
    except PermissionError:
        return False, "Le tableau est ouvert dans Excel : ferme-le puis réessaie.", False
    return True, f"{vals['Entreprise']} ajoutée au suivi ({statut}).", False
