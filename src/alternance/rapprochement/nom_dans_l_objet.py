import re
import rapprochement


def nom_dans_l_objet(sujet, entreprise):
    """Vrai si l'objet parle d'une candidature et cite le nom complet de l'entreprise, en mots entiers
    (« Retour candidature - Forgeval Dev » pour « Forgeval Dev » ; pas « Forgevalia »). Nom d'au moins 4 lettres
    sans les mots courants (« Groupe », « Solutions »… seuls ne suffisent pas)."""
    s = rapprochement._sans_accents(sujet or "")
    if not re.search(r"candidat|postul|application", s):
        return False
    mots = [m for m in re.split(r"[^a-z0-9]+", rapprochement._sans_accents(entreprise or "")) if m]
    if len("".join(m for m in mots if m not in rapprochement.MOTS_COURANTS)) < 4:
        return False
    return bool(re.search(r"(?<![a-z0-9])" + r"[^a-z0-9]+".join(map(re.escape, mots)) + r"(?![a-z0-9])", s))
