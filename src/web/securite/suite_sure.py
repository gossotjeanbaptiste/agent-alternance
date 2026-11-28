def suite_sure(suite):
    """Page où revenir après la connexion : seulement un chemin de l'interface (pas un autre site)."""
    suite = suite or "/"
    return suite if suite.startswith("/") and not suite.startswith("//") and "\\" not in suite else "/"
