import urllib.request


def _reachable(url):
    try:
        urllib.request.urlopen(f"{url}/models", timeout=3)
        return True
    except Exception:
        return False
