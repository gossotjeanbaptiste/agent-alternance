import re
from suivi import ailleurs_lecture


def _lire_la_bonne_alternance(m, sujet):
    """Mail de La Bonne Alternance : candidature envoyée, échec d'envoi, suite donnée, refus ; None sinon."""
    if trouve := re.match(r"Votre candidature chez (.+)$", sujet, re.I):
        lieu = re.search(r"envoyée à .+?\](?:,)? (.+?)\. J", ailleurs_lecture._texte(m["corps"]))
        return ailleurs_lecture.Lu(ailleurs_lecture._propre(trouve.group(1)), "automatique", "La Bonne Alternance", "Candidature spontanée",
                  lieu.group(1).strip() if lieu else "")
    if trouve := re.match(r"Votre candidature n'a pas pu être envoyée à (.+)$", sujet, re.I):
        return ailleurs_lecture.Lu(ailleurs_lecture._propre(trouve.group(1)), "echec", "La Bonne Alternance",
                  resume="La Bonne Alternance n'a pas pu envoyer la candidature (adresse de l'entreprise erronée)")
    if trouve := re.match(r"Suite donnée à votre candidature - (.+)$", sujet, re.I):
        return ailleurs_lecture._classee(m, ailleurs_lecture._propre(trouve.group(1)), "La Bonne Alternance")
    # refus envoyé par l'entreprise depuis La Bonne Alternance : la décision est dans l'objet, pas besoin du modèle
    if trouve := re.match(r"R[ée]ponse n[ée]gative de (.+?) à la candidature de .+$", sujet, re.I):
        return ailleurs_lecture.Lu(ailleurs_lecture._propre(trouve.group(1)), "refus", "La Bonne Alternance",
                  resume="Réponse négative de l'entreprise, envoyée via La Bonne Alternance")
    return None
