import os
import avancement


def finir(code=0):
    if os.environ.get("LMAGENT_BOUCLE"):        # la boucle note la fin après le dernier passage
        return
    avancement._maj(fini=True, code=code, etape="Terminée" if not code else
                    "Arrêtée : problème de messagerie" if code == avancement.CODE_MESSAGERIE else "Terminée avec une erreur", detail="", k=None, n=None)
