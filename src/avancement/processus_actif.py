import subprocess
import avancement


def processus_actif(pid):
    """Vrai si le processus pid tourne encore et fait tourner LMAgent (numéro repris par un autre programme : non)."""
    try:
        r = subprocess.run(["tasklist", "/FI", f"PID eq {int(pid)}", "/NH", "/FO", "CSV"], capture_output=True,
                           text=True, errors="replace", timeout=10)
    except (OSError, ValueError, subprocess.SubprocessError):
        return False
    premiere = r.stdout.strip().splitlines()[0].lower() if r.stdout.strip() else ""
    return premiere.startswith('"') and premiere.split('","')[0].strip('"') in avancement.PROCESSUS
