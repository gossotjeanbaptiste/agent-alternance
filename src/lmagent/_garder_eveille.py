def _garder_eveille(actif):
    """Pendant une routine, le PC ne se met pas en veille pour inactivité (réglage interface.empecher_veille)."""
    try:
        import eveil
        if not actif:
            eveil.empecher_veille(False)
            return
        import reglages
        if reglages.valeur("interface.empecher_veille"):
            eveil.empecher_veille(True)
    except Exception:
        pass    # jamais de quoi empêcher une routine
