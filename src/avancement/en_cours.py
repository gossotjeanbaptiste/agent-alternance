import os
import avancement


def en_cours():
    """Avancement de la routine qui tourne en ce moment (lancée par l'interface ou programmée), sinon None.
    Routine arrêtée net (fichier resté « pas fini ») dont le numéro a été repris par un autre programme, même LMAgent
    ou Python : écartée grâce à l'heure de création du processus."""
    d = avancement.lire()
    if not d or d.get("fini") or not d.get("pid") or int(d["pid"]) == os.getpid():
        return None
    if d.get("cree") is not None and avancement.creation(d["pid"]) != d["cree"]:
        return None
    if not avancement.processus_actif(d["pid"]):
        return None
    return d
