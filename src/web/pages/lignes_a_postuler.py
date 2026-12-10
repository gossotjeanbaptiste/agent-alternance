import suivi_donnees
import pages


def lignes_a_postuler():
    """Lignes de la page À postuler, dans son ordre : formulaires d'abord, puis les candidatures par mail
    (brouillons à envoyer), puis les adresses à trouver."""
    ordre = {"Brouillon": 1, pages.ADRESSE_A_TROUVER: 2}
    a_faire = [l for l in suivi_donnees.lire() if l.get("Statut") in pages.PAGE_A_POSTULER]
    a_faire.sort(key=lambda l: ordre.get(l.get("Statut"), 0))
    return a_faire
