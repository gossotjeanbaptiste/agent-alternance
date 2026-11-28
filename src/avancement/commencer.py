from datetime import datetime
import os
import avancement


def commencer(routine, total=1, essai=False):
    """Début d'une routine (ou de sa boucle de passages) : ce processus en est le responsable."""
    if os.environ.get("LMAGENT_BOUCLE"):        # passage d'une boucle : la boucle a déjà tout noté
        return
    avancement._ecrire({"pid": os.getpid(), "cree": avancement.creation(os.getpid()), "routine": routine, "essai": essai, "passage": 1, "total": total,
             "etape": "Démarrage", "detail": "", "k": None, "n": None, "fini": False, "code": None,
             "debut": datetime.now().isoformat(timespec="seconds"), "maj": datetime.now().isoformat(timespec="seconds"),
             "sortie": os.environ.get("LMAGENT_SORTIE") or ""})
