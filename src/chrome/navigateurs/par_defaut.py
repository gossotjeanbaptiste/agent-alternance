from chrome import navigateurs


def par_defaut():
    """Clé du navigateur par défaut de Windows (« chrome » compris), ou None si inconnu."""
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\Shell\Associations"
                            r"\UrlAssociations\https\UserChoice") as k:
            progid = str(winreg.QueryValueEx(k, "ProgId")[0])
    except (ImportError, OSError):
        return None
    return next((cle for debut, cle in navigateurs.PROGID if progid.startswith(debut)), None)
