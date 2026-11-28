import json
import reglages_web


def _ecrire_fichiers(changes, donnees):
    """Écrit chaque config qui a changé. Renvoie un message d'erreur, ou None si tout est écrit."""
    for fichier, n in changes.items():
        if not n:
            continue
        try:
            reglages_web.FICHIERS[fichier]().write_text(json.dumps(donnees[fichier], ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        except Exception as e:
            return f"Écriture impossible : {e}"
    return None
