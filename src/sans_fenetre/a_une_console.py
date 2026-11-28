def a_une_console():
    """Vrai si le processus a une fenêtre de console (que ses commandes partagent sans en ouvrir d'autre)."""
    try:
        import ctypes
        return bool(ctypes.windll.kernel32.GetConsoleWindow())
    except (AttributeError, OSError):
        return True
