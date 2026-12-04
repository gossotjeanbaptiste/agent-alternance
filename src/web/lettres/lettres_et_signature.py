import time
import lettres


def lettres_et_signature():
    """({clé: lettre}, signature) depuis le cache (relu toutes les interface.cache_lettres_minutes).
    Jamais lu ou remis à zéro (quand = 0 : bouton Recharger, brouillon changé, fin de routine) : lu tout de suite.
    Seulement trop vieux : renvoyé tel quel et relu en arrière-plan (la lecture d'Outlook prend quelques secondes)."""
    import reglages
    if time.time() - lettres.CACHE["quand"] > 60 * int(reglages.valeur("interface.cache_lettres_minutes")):
        if lettres.CACHE["quand"]:
            lettres.relire_en_fond()
        else:
            lettres._relire()
    return lettres.CACHE["lettres"], lettres.CACHE["signature"]
