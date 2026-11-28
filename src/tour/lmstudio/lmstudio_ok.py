import urllib.request
from tour import lmstudio


def lmstudio_ok(timeout=3):
    try:
        urllib.request.urlopen(f"{lmstudio.T['url_lmstudio']}/models", timeout=timeout)
        return True
    except Exception:
        return False
