import time
import lettres


def _relire():
    """Relit les lettres (brouillons de la messagerie, lettres enregistrées) et la signature dans lettres.CACHE.
    Une seule lecture à la fois (page et relecture en arrière-plan) : l'autre attend puis repart du cache
    (pas de seconde lecture si celle qu'elle attendait s'est finie entre-temps)."""
    debut = time.time()
    with lettres.VERROU:
        if lettres.CACHE["quand"] >= debut:
            return
        import pythoncom
        import postuler
        ferme = lettres._outlook_ferme()
        pythoncom.CoInitialize()  # Outlook (COM) depuis un fil du serveur web
        try:
            lus, sig = postuler.lettres_des_brouillons(lire_messagerie=not ferme), postuler.signature()
        finally:
            pythoncom.CoUninitialize()
        lettres.CACHE["lettres"], lettres.CACHE["signature"] = lus, sig
        lettres.CACHE["note"] = ("Outlook classique fermé : les lettres des candidatures par mail ne sont pas affichées "
                                 "(ouvre Outlook puis recharge la page)." if ferme else None)
        # Outlook fermé : pas de cache, il sera lu dès qu'il sera ouvert
        lettres.CACHE["quand"] = 0 if ferme else time.time()
