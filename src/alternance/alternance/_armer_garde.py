import commun
import reglages
import threading
import alternance


def _armer_garde():
    """Garde-fou : si la LECTURE d'Outlook dépasse le délai réglé (connexion demandée, Outlook bloqué...),
    on arrête proprement. Il est désactivé dès qu'Outlook a été lu (voir mettre_a_jour)."""
    garde = int(reglages.valeur("outlook.garde_minutes"))
    commun.GARDE = threading.Timer(garde * 60, alternance._outlook_bloque)
    commun.GARDE.daemon = True
    commun.GARDE.start()
