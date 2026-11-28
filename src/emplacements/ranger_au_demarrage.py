import emplacements


def ranger_au_demarrage(journal=print):
    """Appelé au démarrage réel de l'appli (commun.py), jamais au simple chargement de ce module :
    lancé depuis le code, range la racine du projet dans perso/."""
    if not emplacements.DEPUIS_LE_CODE:
        return []
    try:
        return emplacements.ranger_racine(journal=journal)
    except OSError as e:      # fichier ouvert ailleurs… : on réessaiera au prochain lancement
        journal(f"⚠️ Rangement dans perso/ impossible pour l'instant ({e})")
        return []
