import tour
from tour import lmstudio


def ouvrir_lmstudio_tour(log=lmstudio._print):
    """Ouvre LM Studio (serveur démarré) DANS ta session Windows de la tour, même verrouillée.
    Passe par une tâche planifiée : un programme lancé directement par SSH serait tué à la
    déconnexion. La tâche est créée automatiquement la première fois."""
    lms = lmstudio.T["lms_tour"].replace("'", "''")
    nom = tour.TACHE_LMSTUDIO
    # tâche recréée à chaque fois (-Force) : le chemin de lms et le port restent ceux des réglages actuels
    script = f"""
$ProgressPreference = 'SilentlyContinue'
$a = New-ScheduledTaskAction -Execute 'powershell.exe' -Argument "-WindowStyle Hidden -NoProfile -Command & '{lms}' server start --port {lmstudio.T['port_serveur']}"
$p = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited
$s = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Minutes 5)
Register-ScheduledTask -TaskName '{nom}' -Action $a -Principal $p -Settings $s -Description 'lm_agent : ouvre LM Studio et son serveur' -Force | Out-Null
Start-ScheduledTask -TaskName '{nom}'
'TACHE_LANCEE'
"""
    log("   ▶️ Ouverture de LM Studio sur la tour...")
    r = tour.ps_distant(script)
    if r is None or "TACHE_LANCEE" not in (r.stdout or ""):
        log(f"   ❌ Impossible de lancer LM Studio sur la tour : {tour.erreur_powershell(r)}")
        return False
    for _ in range(30):
        if tour.lmstudio_ok():
            log("   ✅ LM Studio ouvert sur la tour, serveur prêt")
            return True
        tour.time.sleep(3)
    log(f"   ❌ LM Studio ne répond pas sur la tour : {tour.diagnostic_lmstudio()}")
    return False
