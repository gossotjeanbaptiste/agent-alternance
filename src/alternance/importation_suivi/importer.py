import importation_suivi


def importer(nom, donnees):
    """Importe le tableau envoyé (nom du fichier, contenu) dans le tableau de suivi de LMAgent. Ordre : copie de
    l'original, lecture et conversion, sauvegarde du tableau actuel, ajout sans doublon, enregistrement d'un seul
    coup. Renvoie (ok, message)."""
    import commun
    original = importation_suivi.copier_original(nom, donnees)
    try:
        lignes, sans_nom = importation_suivi.convertir(importation_suivi.lire_fichier(nom, donnees))
    except ValueError as e:
        return False, f"Import impossible : {e}. (Fichier gardé tel quel : {original.name})"
    if not lignes:
        return False, f"Aucune candidature trouvée dans ce fichier. (Fichier gardé tel quel : {original.name})"
    chemin = commun.chemin_tableau()
    sauvegarde = importation_suivi._sauvegarder_tableau(chemin)
    s = importation_suivi.tableau.Suivi(chemin)
    ajoutees, doublons = importation_suivi._ajouter_sans_doublon(s, lignes)
    s.mise_en_forme()
    try:
        s.enregistrer_sur()
    except PermissionError:
        return False, "Le tableau est ouvert dans Excel : ferme-le puis réessaie."
    message = f"{ajoutees} candidature(s) ajoutée(s), {doublons} déjà dans le tableau"
    message += f", {sans_nom} ligne(s) sans nom d'entreprise laissée(s) de côté" if sans_nom else ""
    gardes = f"fichier d'origine gardé tel quel : {original.name}"
    gardes += f" ; ancien tableau sauvegardé : {sauvegarde.name}" if sauvegarde else ""
    return True, f"{message}. ({gardes}, dossier « {importation_suivi.DOSSIER} » de tes données)"
