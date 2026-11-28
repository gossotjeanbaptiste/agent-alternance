from rapport import ia


def _travail(r, type_="moi"):
    import redaction
    try:
        ia.ETAT.update(etat="fini", fichier=ia.rediger(r, type_), message="Rapport rédigé.")
    except SystemExit:                       # serveur du modèle injoignable (agent.ensure_server)
        ia.ETAT.update(etat="erreur", message="Le modèle ne répond pas : vérifie LM Studio (sur la tour ou ce PC).")
    except Exception as e:
        ia.ETAT.update(etat="erreur", message=f"Rédaction impossible : {e}")
    finally:
        try:
            import agent
            agent.liberer_modele()           # sinon le modèle resterait chargé tant que l'interface tourne
        except Exception:
            pass
        redaction.VERROU.release()
