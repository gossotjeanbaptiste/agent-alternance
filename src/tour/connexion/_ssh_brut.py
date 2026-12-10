import subprocess
from tour import connexion


def _ssh_brut(cible, commande, timeout=90):
    r = subprocess.run(
        ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=8", "-o", "StrictHostKeyChecking=accept-new",
         cible, commande],
        capture_output=True, timeout=timeout)
    r.stdout, r.stderr = connexion._decoder(r.stdout), connexion._decoder(r.stderr)
    return r
