import re
import outlook


def texte_mail(item, maxi=3500):
    """Texte d'un mail envoyé, sans la signature ni les longues lignes vides."""
    try:
        t = item.Body or ""
    except Exception:
        return ""
    debut = (outlook.CFG.get("debut_signature") or "").strip()  # ex. "Prénom NOM" : 1re ligne de ta signature
    i = t.replace("\r\n", "\n").find(debut + "\n") if debut else -1
    if i > 200:
        t = t.replace("\r\n", "\n")[:i]
    t = re.sub(r"\n\s*\n\s*\n+", "\n\n", t.replace("\r\n", "\n")).strip()
    return t[:maxi]
