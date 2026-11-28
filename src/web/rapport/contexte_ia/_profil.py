from rapport import contexte_ia


def _profil():
    try:
        import commun
        return commun.PROFIL.strip()[:contexte_ia.MAX_PROFIL]
    except Exception:
        return ""
