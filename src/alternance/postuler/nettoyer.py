import re


def nettoyer(corps, garder_signature=False):
    """Texte du brouillon -> lettre seule (sans la ligne du lien, ni la signature Outlook).
    garder_signature=True : brouillon de mail, affiché tel qu'il partira (signature comprise)."""
    t = corps.replace("\r\n", "\n")
    t = re.sub(r"^\s*Lien pour postuler\s*:.*\n+", "", t)
    fin = t.rfind("Cordialement")
    if fin != -1 and not garder_signature:
        t = t[:fin] + "Cordialement,"
    return re.sub(r"\n{3,}", "\n\n", t).strip()
