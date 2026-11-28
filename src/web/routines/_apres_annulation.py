from datetime import datetime
import routines


def _apres_annulation(fichier):
    """Note l'annulation dans le journal de la routine et décharge le modèle en arrière-plan."""
    try:
        with open(fichier, "a", encoding="utf-8") as f:
            f.write(f"\n⛔ Routine annulée depuis l'interface à {datetime.now():%H:%M:%S}.\n")
    except (OSError, TypeError):   # journal inconnu (routine lancée depuis le code)
        pass
    import threading
    threading.Thread(target=routines.decharger_modele, daemon=True).start()
    return True, "Routine annulée : ce qui était fait est gardé, le modèle est déchargé."
