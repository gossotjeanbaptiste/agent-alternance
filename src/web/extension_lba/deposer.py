import secrets
import extension_lba


def deposer(donnees):
    """Garde les données pour l'extension ; renvoie le jeton à usage unique."""
    jeton = secrets.token_urlsafe(32)
    with extension_lba.VERROU:
        extension_lba._purger(extension_lba.time.time())
        extension_lba.EN_ATTENTE[jeton] = (extension_lba.time.time() + extension_lba.DUREE_S, donnees)
    return jeton
