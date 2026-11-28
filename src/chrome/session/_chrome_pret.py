from chrome import session


def _chrome_pret():
    try:
        session._json("/json/version")
        return True
    except Exception:
        return False
