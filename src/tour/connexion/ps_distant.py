import base64
import subprocess
import tour


def ps_distant(script, timeout=90):
    """Exécute un script PowerShell sur la tour (par le chemin SSH qui marche)."""
    cible = tour._cible_ssh()
    if not cible:
        return None
    code = base64.b64encode((tour.connexion.UTF8 + "\n" + script).encode("utf-16-le")).decode()
    try:
        return tour._ssh_brut(cible, f"powershell -NoProfile -EncodedCommand {code}", timeout=timeout)
    except subprocess.TimeoutExpired:
        return None
