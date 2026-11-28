import re


def _date_traitee(texte):
    return texte[:16] if re.match(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", texte) else ""
