def sans_lumieres():
    """Vrai si les formes de lumière du fond sont coupées (réglage « interface.formes_lumiere ») : la page reçoit alors
    data-lumieres="non" sur <html>. Pas encore de configuration (premier lancement) : elles restent."""
    try:
        import reglages
        return reglages.valeur("interface.formes_lumiere") is False
    except Exception:
        return False
