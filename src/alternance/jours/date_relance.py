from datetime import timedelta
import jours


def date_relance(depuis):
    return jours.prochain_ouvrable(depuis + timedelta(days=jours.CFG["relance_apres_jours"]))
