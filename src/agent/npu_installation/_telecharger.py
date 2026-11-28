import hashlib
import urllib.request


def _telecharger(url, cible, log):
    """Télécharge url dans cible ; renvoie son empreinte SHA-256. Journal tous les 10 %."""
    h, recu, palier = hashlib.sha256(), 0, 0
    with urllib.request.urlopen(url, timeout=60) as r, open(cible, "wb") as f:
        total = int(r.headers.get("Content-Length") or 0)
        while bloc := r.read(1 << 20):
            f.write(bloc)
            h.update(bloc)
            recu += len(bloc)
            if total and recu * 10 // total > palier:
                palier = recu * 10 // total
                log(f"   … {palier * 10} % ({recu >> 20} Mo)")
    return h.hexdigest()
