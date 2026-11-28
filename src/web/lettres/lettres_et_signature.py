import time
import lettres


def lettres_et_signature():
    import reglages
    if time.time() - lettres.CACHE["quand"] > 60 * int(reglages.valeur("interface.cache_lettres_minutes")):
        import pythoncom
        import postuler
        ferme = lettres._outlook_ferme()
        pythoncom.CoInitialize()  # Outlook (COM) depuis un fil du serveur web
        try:
            lettres.CACHE["lettres"] = postuler.lettres_des_brouillons(lire_messagerie=not ferme)
            lettres.CACHE["signature"] = postuler.signature()
        finally:
            pythoncom.CoUninitialize()
        lettres.CACHE["note"] = ("Outlook classique fermé : les lettres des candidatures par mail ne sont pas affichées "
                         "(ouvre Outlook puis recharge la page)." if ferme else None)
        if not ferme:  # Outlook fermé : pas de cache, il sera lu dès qu'il sera ouvert
            lettres.CACHE["quand"] = time.time()
    return lettres.CACHE["lettres"], lettres.CACHE["signature"]
