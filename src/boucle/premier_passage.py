import os


def premier_passage():
    """Vrai hors boucle ou pour le premier passage d'une routine lancée plusieurs fois d'affilée."""
    return os.environ.get("LMAGENT_PASSAGE", "1") in ("", "1")
