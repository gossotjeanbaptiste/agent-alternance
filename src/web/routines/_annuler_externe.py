from pathlib import Path
import routines


def _annuler_externe():
    """Arrête une routine programmée : seulement si son numéro de processus fait bien tourner LMAgent."""
    import avancement
    d = routines.externe()
    if not d:
        return False, "Aucune routine en cours."
    if not avancement.en_cours():          # revérifié juste avant l'arrêt (numéro et heure de création du processus)
        routines._EXTERNE["quand"] = 0
        return False, "Cette routine n'est plus en cours."
    routines.subprocess.run(["taskkill", "/PID", str(int(d["pid"])), "/T", "/F"], capture_output=True,
                   creationflags=getattr(routines.subprocess, "CREATE_NO_WINDOW", 0))
    routines._EXTERNE["quand"] = 0
    avancement.annulee()
    return routines._apres_annulation(routines.fichier_du_journal(Path(d.get("sortie") or "").name, prefixe="web_"))
