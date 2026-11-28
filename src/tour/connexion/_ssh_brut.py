import subprocess


def _ssh_brut(cible, commande, timeout=90):
    return subprocess.run(
        ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=8", "-o", "StrictHostKeyChecking=accept-new",
         cible, commande],
        capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)
