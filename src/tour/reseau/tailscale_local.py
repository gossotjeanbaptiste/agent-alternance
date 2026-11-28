from pathlib import Path
import subprocess
import tour
from tour import reseau


def tailscale_local(log=reseau._print):
    """Vérifie Tailscale sur CE PC et le relance s'il est arrêté."""
    exe = tour.TAILSCALE_LOCAL if Path(tour.TAILSCALE_LOCAL).exists() else "tailscale"
    try:
        st = subprocess.run([exe, "status"], capture_output=True, text=True,
                            encoding="utf-8", errors="replace", timeout=15)
    except Exception as e:
        log(f"   ⚠️ Tailscale introuvable sur ce PC ({e})")
        return False
    sortie = (st.stdout + st.stderr).lower()
    if st.returncode == 0 and "stopped" not in sortie and "logged out" not in sortie:
        return True
    if "logged out" in sortie or "log in" in sortie:
        log("   ⚠️ Tailscale de ce PC est déconnecté du compte : reconnecte-toi dans l'appli Tailscale")
        return False
    log("   ▶️ Tailscale arrêté sur ce PC : relance...")
    subprocess.run([exe, "up"], capture_output=True, text=True, timeout=60)
    tour.time.sleep(3)
    return True
