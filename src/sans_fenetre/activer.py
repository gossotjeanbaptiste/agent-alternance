import subprocess
import sys
import sans_fenetre


def activer():
    """À appeler une fois au démarrage (lmagent.main)."""
    if sys.platform == "win32" and subprocess.Popen.__init__ is not sans_fenetre._init:
        subprocess.Popen.__init__ = sans_fenetre._init
