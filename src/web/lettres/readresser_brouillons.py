import lettres


def readresser_brouillons():
    """Juste après l'import des adresses trouvées : brouillons encore adressés à « (adresse à trouver) » réadressés
    à l'adresse notée dans le tableau. Renvoie la phrase à ajouter au message de la page ("" s'il n'y a rien à
    faire). Outlook classique fermé : il n'est pas lancé, la routine Relances s'en chargera."""
    import commun
    import pythoncom
    import readressage
    from messagerie import nom_messagerie, ouvrir
    from tableau import Suivi
    liste = readressage.paires(Suivi(commun.chemin_tableau()))
    if not liste:
        return ""
    if lettres._outlook_ferme():
        return f" Brouillons pas encore réadressés ({nom_messagerie()} est fermé) : la routine Relances le fera."
    pythoncom.CoInitialize()
    try:
        faites, erreurs = readressage.readresser(ouvrir(), liste)
    except (Exception, SystemExit) as e:
        return f" Brouillons non réadressés ({e}) : la routine Relances réessaiera."
    finally:
        pythoncom.CoUninitialize()
    lettres.CACHE["quand"] = 0   # la liste des lettres a changé
    message = (f" {len(faites)} brouillon(s) réadressé(s) à l'adresse trouvée dans {nom_messagerie()} : relis-les "
               "puis envoie-les.") if faites else ""
    if erreurs:
        message += f" Non réadressé(s) : {'; '.join(erreurs[:5])} (la routine Relances réessaiera)."
    return message
