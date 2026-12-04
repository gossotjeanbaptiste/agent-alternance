import reglages
from suivi import relance


def _rediger(ent, contact, nb, t_envoi, consigne_ton, transfert):
    return relance.llm(
        f"{relance.PROFIL}\n\n---\nÉcris un mail de RELANCE n°{nb} (court : {reglages.valeur('redaction.longueur_relance')}) pour la candidature "
        f"envoyée le {t_envoi:%d/%m/%Y} à « {ent} »"
        f"{' (contact : ' + contact + ')' if contact else ''}, restée sans réponse.\n"
        f"{consigne_ton}\n"
        "Rappelle brièvement la candidature, réaffirme l'intérêt, redis la disponibilité, "
        "propose un échange. "
        + ("Le mail précédent sera transféré en dessous. " if transfert
           else "Le CV et le calendrier d'alternance sont joints à nouveau. ")
        + "Termine par « Cordialement, ». "
        "Pas de signature, pas d'objet : uniquement le corps du mail.\n" + relance.PROJETS_SANS_NOM
        + relance.interdits())
