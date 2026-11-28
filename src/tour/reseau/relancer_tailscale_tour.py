import subprocess
import tour
from tour import reseau


def relancer_tailscale_tour(log=reseau._print):
    """Tour allumée mais Tailscale coupé : relance par SSH via le réseau local."""
    if not tour.ssh_lan_ok():
        return False
    log("   ▶️ Tailscale coupé sur la tour : relance par le réseau local...")
    ts = reseau.T["tailscale_tour"]
    commande = ('powershell -NoProfile -Command "if ((Get-Service Tailscale).Status -ne \'Running\') '
                "{ Start-Service Tailscale; Start-Sleep 3 }; & '" + ts + "' up\"")
    try:
        tour._ssh_brut(reseau.T["ssh_lan"], commande)
    except subprocess.TimeoutExpired:
        pass
    for _ in range(10):
        if tour.ssh_ok():
            log("   ✅ Tailscale de la tour relancé")
            return True
        tour.time.sleep(3)
    log("   ❌ Tailscale de la tour ne revient pas (compte déconnecté ?)")
    return False
