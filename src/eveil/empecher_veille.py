import eveil


def empecher_veille(actif=True):
    """actif : Windows ne met pas le PC en veille pour inactivité tant que ce processus tourne (levé tout seul à sa
    fin) ; False : comme avant. Renvoie True si Windows a accepté. Jamais d'erreur : la routine passe avant."""
    try:
        import ctypes
        f = ctypes.WinDLL("kernel32").SetThreadExecutionState
        f.argtypes, f.restype = [ctypes.c_uint], ctypes.c_uint
        return bool(f(eveil.CONTINU | (eveil.SYSTEME if actif else 0)))
    except (OSError, AttributeError, ImportError):
        return False
