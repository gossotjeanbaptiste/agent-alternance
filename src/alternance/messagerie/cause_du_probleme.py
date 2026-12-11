import messagerie


def cause_du_probleme(erreur):
    """Ce qui ne va pas avec la messagerie, en clair, et quoi faire : dernier message d'une routine arrêtée."""
    texte = str(erreur) or type(erreur).__name__
    if messagerie.type_messagerie() != "imap":
        if not messagerie.processus.tourne("OUTLOOK.EXE"):
            return ("L'Outlook classique s'est fermé (plantage ?) et ne s'est pas rouvert. Ouvre-le, connecte-toi si une "
                    "fenêtre le demande, attends la fin de la synchronisation, puis relance la routine. "
                    f"(dernière erreur : {texte})")
        return ("L'Outlook classique est ouvert mais ne répond pas : une fenêtre (connexion, mot de passe, message "
                "d'erreur) attend sans doute une réponse. Réponds-y ; sinon ferme complètement Outlook (Gestionnaire des "
                f"tâches) et rouvre-le, puis relance la routine. (dernière erreur : {texte})")
    if isinstance(erreur, SystemExit) and not getattr(erreur, "passager", False):
        return texte     # connexion refusée : le message dit déjà quoi faire (mot de passe d'application, IMAP)
    serveur = ((messagerie.CFG.get("messagerie") or {}).get("imap") or {}).get("serveur") or "le serveur IMAP"
    if "getaddrinfo" in texte:
        return (f"{serveur} est introuvable : ce PC n'a plus Internet, ou le nom du serveur est mal écrit "
                "(Paramètres → Messagerie). Vérifie ta connexion (ouvre un site), puis relance la routine.")
    return (f"La connexion à {serveur} a coupé et ne revient pas. Vérifie ta connexion Internet (ouvre un site), puis "
            "que ta messagerie marche (pour Gmail : IMAP activé, mot de passe d'application toujours valide — il est "
            f"annulé quand tu changes ton mot de passe Google), puis relance la routine. (dernière erreur : {texte})")
