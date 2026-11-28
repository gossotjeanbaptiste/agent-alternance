import re
import urllib.request


def _racine(url):
    u = urllib.parse.urlparse(url if url.startswith("http") else "https://" + url)
    return re.sub(r"^www\.", "", u.netloc.lower())
