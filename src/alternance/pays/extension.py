import urllib.parse


def extension(url):
    """« https://www.pixelo.fr/contact » -> « fr »."""
    hote = urllib.parse.urlparse(url if "//" in url else "https://" + url).hostname or ""
    return hote.rsplit(".", 1)[-1].lower() if "." in hote else ""
