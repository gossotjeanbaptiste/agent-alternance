from datetime import datetime
import os
import routines


def lancer(nom, essai=False, fois=1, depuis=None):
    """Lance la routine (fois passages d'affilée) dans un processus séparé ;
    sa sortie va dans logs/web_<date>_<nom>.txt."""
    import reglages
    fois = max(1, min(int(fois), int(reglages.valeur("interface.passages_max"))))
    routines.LOGS.mkdir(exist_ok=True)
    suffixe = (f"_x{fois}" if fois > 1 else "") + ("_essai" if essai else "")
    fichier = routines.LOGS / f"web_{datetime.now():%Y%m%d_%H%M%S}_{nom}{suffixe}.txt"
    sortie = open(fichier, "a", encoding="utf-8")   # ajout en fin de fichier, quel que soit le processus qui écrit
    # LMAGENT_SORTIE : l'exe installé (sans console) écrit lui-même dans ce fichier
    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1", LMAGENT_SORTIE=str(fichier))
    cmd = routines.commande(nom, essai, fois, depuis)
    proc = routines.subprocess.Popen(cmd, cwd=routines.ROOT, stdout=sortie, stderr=routines.subprocess.STDOUT, env=env,
                            creationflags=getattr(routines.subprocess, "CREATE_NO_WINDOW", 0))
    libelle = nom + (f" ×{fois}" if fois > 1 else "") + (f", mails depuis le {depuis:%d/%m}" if depuis else "")
    libelle += " (essai)" if essai else ""
    routines.ROUTINE.update(proc=proc, nom=libelle, fichier=fichier, debut=datetime.now(), annulee=False)
