import re
from suivi import ailleurs_lecture


def lire_format_connu(m):
    """Lu, None (rien à voir avec une candidature envoyée), ou ... (format inconnu : à confier au modèle)."""
    sujet, plateforme = m["sujet"].strip(), ailleurs_lecture._plateforme(m["de"])
    if plateforme == "HelloWork":
        if trouve := re.match(r"Votre candidature est arrivée chez (.+)$", sujet, re.I):
            poste = re.search(r"[\"“](.+?)[\"”] pour l'entreprise", ailleurs_lecture._texte(m["corps"]))
            return ailleurs_lecture.Lu(ailleurs_lecture._propre(trouve.group(1)), "automatique", "HelloWork", poste.group(1).strip() if poste else "")
        return None                       # « Finalisez votre candidature… », offres, conseils
    if plateforme == "Indeed":
        if trouve := re.match(r"Candidatures via Indeed : (.+?)(?: \| (.+))?$", sujet, re.I):
            return ailleurs_lecture.Lu(ailleurs_lecture._propre(trouve.group(2)), "automatique", "Indeed", trouve.group(1).strip()) if trouve.group(2) else None
        if trouve := re.match(r"Des nouvelles de votre candidature pour (.+)$", sujet, re.I):
            return ailleurs_lecture._classee(m, ailleurs_lecture._propre(trouve.group(1)), "Indeed")
        return None
    if plateforme == "LinkedIn":
        if trouve := re.search(r"votre candidature a été envoyée à (.+)$", sujet, re.I):
            return ailleurs_lecture.Lu(ailleurs_lecture._propre(trouve.group(1)), "automatique", "LinkedIn")
        return None                       # « déposez votre candidature maintenant… », réseau, alertes
    if plateforme == "La Bonne Alternance":
        return ailleurs_lecture._lire_la_bonne_alternance(m, sujet)
    if not ailleurs_lecture.SUJET_CANDIDATURE.search(sujet) or ailleurs_lecture.PAS_UNE_CANDIDATURE.search(sujet):
        return None
    return ...
