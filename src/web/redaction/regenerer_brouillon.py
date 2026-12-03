import redaction


def regenerer_brouillon(n_ligne, entreprise):
    """« 🔁 Régénérer un brouillon » (page À postuler, brouillon introuvable) : nouveau brouillon écrit par le
    modèle (la tour, sinon ce PC), puis le modèle est déchargé. Outlook classique : COM préparé pour ce fil.
    Renvoie (ok, message)."""
    if redaction.routines.en_cours():
        return False, "Une routine est en cours (elle utilise le modèle) : attends qu'elle se termine."
    if not redaction.VERROU.acquire(blocking=False):
        return False, "Une rédaction est déjà en cours : attends qu'elle se termine."
    import pythoncom
    pythoncom.CoInitialize()
    try:
        return redaction._regenerer(n_ligne, entreprise)
    except SystemExit:            # serveur du modèle injoignable (agent.ensure_server)
        return False, "Le modèle ne répond pas : vérifie LM Studio (sur la tour ou ce PC), puis réessaie."
    except Exception as e:
        return False, f"Nouveau brouillon impossible : {e}"
    finally:
        pythoncom.CoUninitialize()
        redaction._apres_redaction()
