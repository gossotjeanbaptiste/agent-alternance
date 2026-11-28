import os
import reglages
import alternance


def _outlook_bloque():
    """Garde-fou déclenché si la lecture de la messagerie dépasse le délai : message, modèle libéré, arrêt."""
    alternance.say(f"❌ {alternance.nom_messagerie()} ne répond pas depuis {reglages.valeur('outlook.garde_minutes')} min. Avec Outlook : ouvre l'Outlook classique, "
        "connecte-toi si demandé, attends la fin de la synchronisation, puis relance. "
        "Avec IMAP : vérifie ta connexion Internet.")
    alternance.agent.liberer_modele()  # os._exit saute le nettoyage automatique : on libère la VRAM avant
    os._exit(2)
