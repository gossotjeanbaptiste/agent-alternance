import tour
from tour import lmstudio


def fermer_lmstudio_si_ouvert(log=lmstudio._print):
    """Ferme LM Studio sur la tour, SEULEMENT si c'est le script qui l'a ouvert."""
    if not tour.LMSTUDIO_OUVERT_PAR_SCRIPT or not lmstudio.T.get("fermer_lmstudio_apres", True):
        return
    tour.LMSTUDIO_OUVERT_PAR_SCRIPT = False
    lms = lmstudio.T["lms_tour"].replace("'", "''")
    tour.ps_distant(f"& '{lms}' server stop | Out-Null; Start-Sleep 2; Stop-Process -Name Bionic -ErrorAction SilentlyContinue")
    log("   🧹 LM Studio fermé sur la tour (il avait été ouvert par le script)")
