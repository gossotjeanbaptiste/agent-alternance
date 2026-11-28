import mise_a_jour


def verifier(appliquer=True, journal=print):
    """Cherche une mise à jour et l'installe si besoin. Renvoie (installation_lancée, message)."""
    if not mise_a_jour.emplacements.INSTALLEE:      # lancé depuis le code : git pull, puis l'interface se relance
        import maj_code
        lancee, message = maj_code.mettre_a_jour(appliquer)
        if lancee:
            journal(f"⬆️ {message}")
            maj_code.lancer_relance()
        return lancee, message
    auto, depot = mise_a_jour.reglages()
    try:
        info = mise_a_jour.derniere_version(depot)
    except Exception as e:
        return False, f"Vérification impossible ({e})."
    if not info:
        return False, "Aucune version publiée avec un installeur."
    if not mise_a_jour.plus_recente(info["version"]):
        return False, f"LMAgent est à jour (version {mise_a_jour.__version__})."
    if not appliquer:
        return False, f"Version {info['version']} disponible (installée version {mise_a_jour.__version__})."
    try:
        msi = mise_a_jour.preparer(info)
    except Exception as e:
        return False, f"Mise à jour {info['version']} abandonnée : {e}"
    journal(f"⬆️ Installation de la version {info['version']}, LMAgent va redémarrer…")
    mise_a_jour.lancer_installation(msi)
    return True, f"Installation de la version {info['version']} : LMAgent redémarre."
