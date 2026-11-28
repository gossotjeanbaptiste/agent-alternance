import re


def nettoyer(texte):
    """Titres de parties sans la consigne recopiée par le modèle (« ## Synthèse — 4 à 6 phrases : … » -> « ## Synthèse ») :
    coupés au premier tiret long ; le titre principal (« # … », avec les dates) est gardé tel quel."""
    return re.sub(r"^(#{2,4}\s.*?)\s+[—–]\s.*$", r"\1", (texte or "").strip(), flags=re.M)
