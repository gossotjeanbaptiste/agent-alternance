import urllib.request
from sites import pages


def _lire(url, maxi=500_000, timeout=12):
    req = urllib.request.Request(url, headers=pages.UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        if "html" not in (r.headers.get("Content-Type") or "html"):
            return "", r.geturl()
        return r.read(maxi).decode("utf-8", errors="replace"), r.geturl()
