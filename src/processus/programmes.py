import processus


def programmes():
    """[(pid, nom du programme)] : lus par Windows, sinon par `tasklist`, sinon liste vide."""
    import ctypes
    try:
        return processus.liste()
    except (AttributeError, OSError, ValueError, ctypes.ArgumentError):     # pas Windows, ctypes refusé…
        pass
    try:
        return processus.liste_tasklist()
    except (OSError, ValueError, processus.subprocess.SubprocessError):
        return []
