from email.utils import parsedate_to_datetime


def _date_locale(valeur):
    """En-tête Date -> datetime locale sans fuseau (comme pour Outlook)."""
    try:
        d = parsedate_to_datetime(valeur)
        if d.tzinfo:
            d = d.astimezone().replace(tzinfo=None)
        return d.replace(second=0, microsecond=0)
    except Exception:
        return None
