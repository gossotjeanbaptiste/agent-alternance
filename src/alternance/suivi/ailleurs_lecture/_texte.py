import re


def _texte(corps):
    return re.sub(r"[\s‌͏\xad]+", " ", corps or "")
