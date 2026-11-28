import icone_tache


def arreter():
    """Retire l'icône (sinon elle reste affichée jusqu'au survol de la souris).
    visible = False la retire tout de suite (stop() ne fait que poster un message : os._exit passerait avant)."""
    icone, icone_tache.ICONE["objet"] = icone_tache.ICONE["objet"], None
    if icone is None:
        return
    for action in (lambda: setattr(icone, "visible", False), icone.stop):
        try:
            action()
        except Exception:
            pass
