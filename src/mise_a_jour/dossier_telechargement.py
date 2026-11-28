import shutil
import mise_a_jour


def dossier_telechargement():
    """Dossier mises_a_jour/ (à côté de logs/), vidé à chaque téléchargement : rien ne s'accumule."""
    d = mise_a_jour.emplacements.dossier("mises_a_jour")
    shutil.rmtree(d, ignore_errors=True)
    d.mkdir(parents=True, exist_ok=True)
    return d
