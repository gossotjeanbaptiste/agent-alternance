import tour
from tour import diagnostic


def etat_windows(timeout=20):
    """Session Windows ouverte sur la tour (LM Studio ne s'y lance que dans une session, même verrouillée) et mise à
    jour de Windows qui attend un redémarrage (lecture seule) : {"session": bool, "maj": bool}, None sans réponse."""
    r = tour.ps_distant("""
$ProgressPreference = 'SilentlyContinue'
'SESSION=' + [string](Get-CimInstance Win32_ComputerSystem).UserName
'MAJ=' + [string]((Test-Path 'HKLM:\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\WindowsUpdate\\Auto Update\\RebootRequired') -or `
  (Test-Path 'HKLM:\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Component Based Servicing\\RebootPending'))
""", timeout=timeout)
    return diagnostic.lire_etat_windows(r.stdout if r else None)
