import time
import routines


def externe():
    """Avancement (src/avancement/) d'une routine qui tourne sans avoir été lancée par cette interface : routine
    programmée par le Planificateur de tâches, ou lancée avant que l'interface soit relancée. None sinon."""
    if routines.lancee_ici():
        return None
    if time.time() - routines._EXTERNE["quand"] > 3:
        import avancement
        routines._EXTERNE.update(quand=time.time(), etat=avancement.en_cours())
    return routines._EXTERNE["etat"]
