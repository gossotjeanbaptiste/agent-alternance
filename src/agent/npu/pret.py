import urllib.request
from agent import npu


def pret():
    """Le modèle est-il chargé et prêt à répondre ? (OVMS répond avant que le modèle soit prêt.)"""
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{npu.PORT}/v2/models/{npu.NOM}/ready", timeout=3) as r:
            return r.status == 200
    except Exception:
        return False
