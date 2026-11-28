import threading
import tour_web


def lancer_action(nom):
    """Lance l'action dans un fil séparé (le réveil peut prendre plusieurs minutes)."""
    if tour_web.ETAT["action"]:
        return False, f"Action « {tour_web.ETAT['action']} » déjà en cours."
    tour_web.ETAT["action"] = nom
    threading.Thread(target=tour_web._executer, args=(nom,), daemon=True).start()
    return True, "Action lancée."
