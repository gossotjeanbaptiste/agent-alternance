import re


def _domaine_du_site(site):
    """« https://www.forgeval-dev.fr/contact » -> « forgeval-dev.fr »."""
    m = re.match(r"(?:https?://)?(?:www\.)?([^/\s:]+)", str(site or "").strip().lower())
    return m.group(1) if m and "." in m.group(1) else ""
