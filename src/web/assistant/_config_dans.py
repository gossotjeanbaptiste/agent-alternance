# --- import d'une installation existante ---------------------------------------------------------
def _config_dans(base):
    for c in (base / "alternance" / "donnees" / "config_alternance.json", base / "alternance" / "config_alternance.json",
              base / "donnees" / "config_alternance.json"):
        if c.exists():
            return c
    return None
