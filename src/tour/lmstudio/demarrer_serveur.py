import subprocess
import tour
from tour import lmstudio


def demarrer_serveur(log=lmstudio._print):
    """Démarre le serveur LM Studio de la tour par SSH (si l'appli est fermée ou le serveur arrêté)."""
    cible = tour._cible_ssh()
    if not cible:
        log("   ❌ Impossible de joindre la tour en SSH pour démarrer LM Studio")
        return False
    if not tour.lmstudio_ouvert_tour():  # appli fermée : on l'ouvre dans ta session
        w = tour.etat_windows()
        if w and not w["session"]:       # dit tout de suite au lieu d'attendre l'échec (~90 s)
            log(f"   ❌ Impossible d'ouvrir LM Studio sur la tour : {tour.SANS_SESSION}")
            return False
        ok = tour.ouvrir_lmstudio_tour(log)
        tour.LMSTUDIO_OUVERT_PAR_SCRIPT = ok
        return ok
    log("   ▶️ Démarrage du serveur LM Studio de la tour...")
    try:
        r = tour._ssh_brut(cible, f"{lmstudio.T['lms_tour']} server start --port {lmstudio.T['port_serveur']}")
    except subprocess.TimeoutExpired:
        r = None
    for _ in range(12):
        if tour.lmstudio_ok():
            log("   ✅ Serveur LM Studio de la tour démarré")
            return True
        tour.time.sleep(3)
    detail = tour.erreur_powershell(r) if r else "délai dépassé"
    log(f"   ❌ Impossible de démarrer le serveur LM Studio de la tour ({detail}) : {tour.diagnostic_lmstudio()}")
    return False
