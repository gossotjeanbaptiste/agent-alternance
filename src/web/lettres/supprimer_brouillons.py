import lettres


def supprimer_brouillons(adresse):
    """Met à la corbeille les brouillons adressés à cette adresse ; renvoie un message pour l'interface."""
    import pythoncom
    from messagerie import nom_messagerie, ouvrir
    pythoncom.CoInitialize()
    try:
        n = ouvrir().supprimer_brouillons(adresse)
    except Exception as e:
        return f"Brouillon non supprimé ({e}) : supprime-le à la main dans {nom_messagerie()}."
    finally:
        pythoncom.CoUninitialize()
    lettres.CACHE["quand"] = 0  # la liste des lettres a changé
    return f"Brouillon mis à la corbeille de {nom_messagerie()}." if n else "Aucun brouillon trouvé pour cette adresse."
