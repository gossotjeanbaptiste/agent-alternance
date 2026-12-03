import emplacements
import json
import reglages_web


def _ecrire_fichiers(changes, donnees):
    """Écrit chaque config qui a changé. Renvoie un message d'erreur, ou None si tout est écrit."""
    for fichier, n in changes.items():
        if not n:
            continue
        try:
            emplacements.ecrire_d_un_coup(reglages_web.FICHIERS[fichier](), json.dumps(donnees[fichier], ensure_ascii=False, indent=2) + "\n")
        except Exception as e:
            return f"Écriture impossible : {e}"
    return None
