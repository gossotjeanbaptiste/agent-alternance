import redaction


def ecrire_ce_qui_manque(n_ligne, entreprise):
    """Rédige ce qui manque pour la ligne n_ligne du tableau. Renvoie (ok, message)."""
    if redaction.routines.en_cours():
        return False, "Une routine est en cours (elle utilise le modèle) : attends qu'elle se termine."
    if not redaction.VERROU.acquire(blocking=False):
        return False, "Une rédaction est déjà en cours : attends qu'elle se termine."
    try:
        return redaction._rediger(n_ligne, entreprise)
    except SystemExit:            # serveur du modèle injoignable (agent.ensure_server)
        return False, "Le modèle ne répond pas : vérifie LM Studio (sur la tour ou ce PC), puis réessaie."
    except Exception as e:
        return False, f"Rédaction impossible : {e}"
    finally:
        redaction._apres_redaction()
