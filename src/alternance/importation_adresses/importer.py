import importation_adresses


def importer(nom, donnees):
    """Note dans le tableau de suivi les adresses trouvées du fichier envoyé (nom, contenu). Ordre : copie de
    l'original, lecture, vérification de chaque ligne, sauvegarde du tableau actuel, enregistrement d'un seul coup
    (rien n'est écrit si aucune adresse n'est retenue). Renvoie (ok, message)."""
    import commun
    imp = importation_adresses.importation_suivi
    original = imp.copier_original(nom, donnees)
    try:
        liste = importation_adresses.trouvees(importation_adresses.lire(nom, donnees))
    except ValueError as e:
        return False, f"Import impossible : {e}. (Fichier gardé tel quel : {original.name})"
    if not liste:
        return False, f"Aucune adresse dans ce fichier (colonne email vide). (Fichier gardé tel quel : {original.name})"
    chemin = commun.chemin_tableau()
    s = importation_adresses.tableau.Suivi(chemin)
    notees, envoyees, refus = importation_adresses._noter(s, liste)
    message = importation_adresses._message(notees, envoyees, refus)
    if not notees:
        return False, f"{message} Tableau inchangé. (Fichier gardé tel quel : {original.name})"
    sauvegarde = imp._sauvegarder_tableau(chemin)
    s.mise_en_forme()
    try:
        s.enregistrer_sur()
    except PermissionError:
        return False, "Le tableau est ouvert dans Excel : ferme-le puis réessaie."
    return True, f"{message} (Ancien tableau sauvegardé : {sauvegarde.name if sauvegarde else '—'}, dossier « {imp.DOSSIER} » de tes données.)"
