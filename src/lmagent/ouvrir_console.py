import sys


def ouvrir_console():
    """Sans console : en ouvre une pour les commandes interactives (--postuler, --maj-tableau, --agent)."""
    import ctypes
    k = ctypes.windll.kernel32
    k.AllocConsole()
    k.SetConsoleOutputCP(65001)
    k.SetConsoleCP(65001)
    sys.stdout = sys.stderr = open("CONOUT$", "w", encoding="utf-8", errors="replace", buffering=1)
    sys.stdin = open("CONIN$", "r", encoding="utf-8", errors="replace")
