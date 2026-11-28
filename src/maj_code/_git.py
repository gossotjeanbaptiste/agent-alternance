import subprocess
import maj_code


def _git(*args, timeout=120):
    """(code de sortie, sortie) d'une commande git lancée dans le dépôt."""
    try:
        r = subprocess.run(["git", *args], cwd=maj_code.RACINE, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=timeout)
    except (OSError, subprocess.TimeoutExpired) as e:
        return 1, str(e)
    return r.returncode, (r.stdout + r.stderr).strip()
