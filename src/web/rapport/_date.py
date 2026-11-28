from datetime import date


def _date(texte):
    try:
        return date.fromisoformat(str(texte or "").strip())
    except ValueError:
        return None
