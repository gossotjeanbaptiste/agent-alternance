import reglages_web


def enregistrer(valeurs):
    """valeurs : {"fichier|chemin": texte ou booléen}. Renvoie (ok, message)."""
    donnees = {f: reglages_web._lire(f) for f in reglages_web.FICHIERS}
    erreurs, changes = reglages_web._appliquer(valeurs, donnees)
    if erreurs:
        return False, "Rien n'est enregistré : " + " ; ".join(erreurs)
    erreur = reglages_web._ecrire_fichiers(changes, donnees)
    if erreur:
        return False, erreur
    reglages_web._copies_en_memoire(changes, donnees)
    total = sum(changes.values())
    return True, (f"{total} réglage(s) enregistré(s). Les routines les prennent dès leur prochain lancement."
                  if total else "Aucun changement.")
