import subprocess
import sans_fenetre


def desactiver():
    subprocess.Popen.__init__ = sans_fenetre._VRAI
