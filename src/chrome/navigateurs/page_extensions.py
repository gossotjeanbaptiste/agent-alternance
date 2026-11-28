def page_extensions(cle):
    """Adresse de la page des extensions (chacun a la sienne ; Opera GX partage celle d'Opera)."""
    return {"edge": "edge://extensions", "brave": "brave://extensions", "vivaldi": "vivaldi://extensions",
            "opera": "opera://extensions", "operagx": "opera://extensions"}.get(cle, "chrome://extensions")
