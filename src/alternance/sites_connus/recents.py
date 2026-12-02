from datetime import date, timedelta


def recents(tout, jours):
    """Les entrées de tout notées il y a moins de jours jours (date illisible : oubliée)."""
    limite = (date.today() - timedelta(days=jours)).isoformat()
    return {k: v for k, v in tout.items() if isinstance(v, dict) and str(v.get("date", "")) > limite}
