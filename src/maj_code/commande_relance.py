from pathlib import Path
import os
import maj_code


def commande_relance(pid=None):
    """PowerShell : attend la fermeture de l'interface, puis la relance (même commande, sans fenêtre ni
    nouvel onglet de navigateur)."""
    from mise_a_jour import _ps
    script_lance = Path(maj_code.sys.argv[0]).resolve() if maj_code.sys.argv and maj_code.sys.argv[0] else maj_code.RACINE / "lmagent.py"
    arguments = ",".join(_ps(chr(34) + a + chr(34)) for a in [str(script_lance), *maj_code.sys.argv[1:]])   # chemins avec espaces
    script = (f"Wait-Process -Id {pid or os.getpid()} -ErrorAction SilentlyContinue; "
              f"$env:{maj_code.SANS_NAVIGATEUR} = '1'; "
              f"Start-Process {_ps(maj_code.sys.executable)} -ArgumentList {arguments} "
              f"-WorkingDirectory {_ps(maj_code.RACINE)} -WindowStyle Hidden")
    return ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", script]
