import subprocess
import tour
from tour import connexion


def ssh(commande_ps, timeout=20):
    """Lance une commande PowerShell sur la tour via SSH (clé, sans mot de passe) ; sortie lue en UTF-8."""
    r = subprocess.run(
        ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=8", "-o", "StrictHostKeyChecking=accept-new",
         tour._cible_ssh() or connexion.T["ssh"], f'powershell -NoProfile -Command "{connexion.UTF8} {commande_ps}"'],
        capture_output=True, timeout=timeout)
    r.stdout, r.stderr = connexion._decoder(r.stdout), connexion._decoder(r.stderr)
    return r
