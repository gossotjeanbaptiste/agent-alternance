import importation_suivi


def statut_lmagent(texte, source=""):
    """(statut de LMAgent, reconnu tel quel ?) d'après le statut d'un autre tableau (« Envoyé », « Refusé »…).
    Vide ou inconnu : « Candidaté (autre canal) » (le texte d'origine est alors gardé dans Notes)."""
    t = importation_suivi.tableau
    for st in t.STATUTS:                                     # déjà un statut de LMAgent (accents, majuscules près)
        if importation_suivi._norm_entete(st) == importation_suivi._norm_entete(texte):
            return st, True
    n = importation_suivi._norm_entete(texte)
    mots = [("a postuler", t.FORMULAIRE), ("a faire", t.FORMULAIRE), ("a envoyer", t.FORMULAIRE),
            ("a contacter", t.FORMULAIRE), ("refus", "Refus"), ("non retenu", "Refus"), ("negati", "Refus"), ("entretien", "Entretien"),
            ("accept", "Accepté"), ("embauch", "Accepté"), ("positi", "Réponse positive"),
            ("disponibilit", t.DISPONIBILITES), ("transmis", t.TRANSMISE), ("relanc", "Relancé"),
            ("sans reponse", "Sans réponse"), ("pas de reponse", "Sans réponse"), ("abandon", "Abandonné"),
            ("invalide", "Adresse invalide"), ("brouillon", "Brouillon")]
    for mot, st in mots:
        if mot in n:
            return st, False
    if any(m in n for m in ("envoy", "candidat", "postul", "fait")):
        canal = f"{texte} {source or ''}"
        return (t.MAIL if "mail" in importation_suivi._norm_entete(canal) else t.statut_par_canal(canal)), False
    return t.C_AUTRE, not n
