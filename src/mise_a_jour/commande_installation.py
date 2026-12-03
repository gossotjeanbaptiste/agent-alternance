from pathlib import Path
import os
import sys
import mise_a_jour


def commande_installation(msi, pid=None, exe=None):
    """Commande PowerShell : attend la fermeture de LMAgent, installe (barre de progression, aucune question ;
    journal dans logs/), relance LMAgent."""
    logs = mise_a_jour.emplacements.dossier("logs")
    logs.mkdir(parents=True, exist_ok=True)
    # journal détaillé de msiexec (~840 Ko) : seuls les 2 derniers sont gardés, plus celui de cette installation
    for vieux in sorted(logs.glob("installation_*.txt"), key=os.path.getmtime)[:-2]:
        vieux.unlink(missing_ok=True)
    journal = logs / f"installation_{Path(msi).stem}.txt"
    script = (f"Wait-Process -Id {pid or os.getpid()} -ErrorAction SilentlyContinue; "
              f"Start-Process msiexec.exe -Wait -ArgumentList "
              f"'/i',{mise_a_jour._ps(chr(34) + str(msi) + chr(34))},'/passive','/norestart','/l*v',{mise_a_jour._ps(chr(34) + str(journal) + chr(34))}; "
              f"Start-Process {mise_a_jour._ps(exe or sys.executable)}")
    return ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", script]
