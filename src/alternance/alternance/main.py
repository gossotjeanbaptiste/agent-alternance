from datetime import datetime
import commun
import alternance


def main(mode=None):
    """mode : "tout" (défaut), "relances" (suivi + relances), "recherche" (nouvelles candidatures)
    ou "mails" (lecture des mails reçus et mise à jour du tableau, sans relance ni recherche)."""
    a = alternance._arguments()
    commun.ESSAI = a.essai
    commun.DEPUIS = a.depuis
    mode = mode or ("relances" if a.relances else "recherche" if a.recherche else "tout")

    alternance.agent.log(f"===== ROUTINE ALTERNANCE ({mode}{', essai' if a.essai else ''}) =====")   # essai : pas compté dans le Rapport
    t0 = datetime.now()
    suivi = alternance.Suivi(commun.chemin_tableau())
    alternance._armer_garde()
    commun.etape(f"Ouverture de {alternance.nom_messagerie()}")
    ol = alternance.MessagerieSurveillee(alternance.ouvrir)   # Outlook planté, connexion coupée : pause, puis reprise
    # le modèle n'est chargé qu'une fois la messagerie ouverte : sans Internet, on s'arrête avant de l'attendre
    commun.etape("Préparation du modèle", "la tour si elle est disponible, sinon ce PC")
    alternance.agent.ensure_server()
    alternance._travailler(mode, suivi, ol)
    alternance.say(f"✅ Routine « {mode} » terminée en {(datetime.now() - t0).seconds // 60} min (modèle : {alternance.agent.SERVEUR}). "
        f"Les brouillons sont dans {alternance.nom_messagerie()}, le suivi dans le tableau Excel.")
