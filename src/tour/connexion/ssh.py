import subprocess
import tour
from tour import connexion


def ssh(commande_ps, timeout=20):
    """Lance une commande PowerShell sur la tour via SSH (clé, sans mot de passe)."""
    return subprocess.run(
        ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=8", "-o", "StrictHostKeyChecking=accept-new",
         tour._cible_ssh() or connexion.T["ssh"], f'powershell -NoProfile -Command "{commande_ps}"'],
        capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
