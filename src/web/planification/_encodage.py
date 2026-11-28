def _encodage():
    """schtasks écrit dans le jeu de caractères de la console (« Prêt » illisible sinon)."""
    import codecs
    try:
        return codecs.lookup("oem").name
    except LookupError:         # hors Windows
        return None
