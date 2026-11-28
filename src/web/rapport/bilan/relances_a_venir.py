from datetime import date
from datetime import timedelta
from rapport import bilan


def relances_a_venir(lignes):
    """Relances prévues dans les JOURS_RELANCES prochains jours, de la plus proche à la plus lointaine."""
    aujourd_hui = date.today()
    return sorted((l for l in lignes if l.get("Statut") in {"Candidaté (mail)", "Relancé"}
                   and bilan.dans(l.get("Relance prévue"), aujourd_hui, aujourd_hui + timedelta(days=bilan.JOURS_RELANCES))),
                  key=lambda l: l["Relance prévue"])
