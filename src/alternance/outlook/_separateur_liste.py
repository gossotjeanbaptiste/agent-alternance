def _separateur_liste():
    """Séparateur de listes de Windows (« ; » en français) : Outlook l'utilise entre les catégories d'un mail."""
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Control Panel\International") as k:
            return winreg.QueryValueEx(k, "sList")[0] or ";"
    except Exception:
        return ";"
