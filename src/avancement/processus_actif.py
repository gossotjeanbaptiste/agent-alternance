import avancement
import processus


def processus_actif(pid):
    """Vrai si le processus pid tourne encore et fait tourner LMAgent (numéro repris par un autre programme : non)."""
    return (processus.nom_du_pid(pid) or "").lower() in avancement.PROCESSUS
