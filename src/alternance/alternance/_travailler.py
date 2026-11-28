import commun
import alternance


def _travailler(mode, suivi, ol):
    """Le travail de la routine selon le mode : suivi et relances, puis nouvelles candidatures ; tableau enregistré."""
    try:
        if mode in ("tout", "relances", "mails"):
            alternance.mettre_a_jour(suivi, ol, relancer=mode != "mails")
            suivi.save()
        else:
            ol.recus(alternance.CFG["alertes_linkedin"]["jours"])  # lecture des alertes LinkedIn
            commun.GARDE.cancel()
        if mode in ("tout", "recherche"):
            alternance.nouvelles_candidatures(suivi, ol)
            commun.etape("Enregistrement du tableau")
            suivi.save()
    finally:
        suivi.save()
