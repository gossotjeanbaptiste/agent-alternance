import theme


def attribut():
    """Valeur de data-theme pour <html> (« clair », « sombre »), ou "" pour suivre le thème du système."""
    try:
        import reglages
        choix = str(reglages.valeur("interface.theme") or "").lower()
    except Exception:            # pas encore de configuration (premier lancement) : thème du système
        return ""
    return next((v for k, v in theme.CHOIX.items() if choix.startswith(k)), "")
