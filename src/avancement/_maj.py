from datetime import datetime
import avancement


def _maj(**champs):
    d = avancement.lire()
    d.update(champs, maj=datetime.now().isoformat(timespec="seconds"))
    avancement._ecrire(d)
