import html as html_lib
import re
import reglages
import sites
import urllib.request
from sites import recherche


def _resultats_web(nom, lieu):
    """Liens des résultats DuckDuckGo pour « nom ville » ; None si la recherche est bloquée ou impossible."""
    attente = float(reglages.valeur("sites.attente_recherche_s")) - (sites.time.time() - recherche.RECHERCHE["derniere"])
    if attente > 0:  # recherches espacées, pour rester poli
        sites.time.sleep(attente)
    recherche.RECHERCHE["derniere"] = sites.time.time()
    ville = re.sub(r"\d{5}", "", (lieu or "").split(",")[-1]).strip()
    q = urllib.parse.urlencode({"q": f"{nom} {ville}".strip()}).encode()
    try:
        req = urllib.request.Request("https://html.duckduckgo.com/html/", data=q, headers=recherche.UA)
        with urllib.request.urlopen(req, timeout=15) as r:
            page = r.read().decode("utf-8", errors="replace")
    except Exception:
        return None
    if "result__a" not in page:  # page anti-robot : on arrête les recherches pour ce passage
        recherche.RECHERCHE["bloquee"] = True
        return None
    liens = []
    for lien in re.findall(r'class="result__a" href="([^"]+)"', page)[:8]:
        lien = html_lib.unescape(lien)
        m = re.search(r"uddg=([^&]+)", lien)
        liens.append(urllib.parse.unquote(m.group(1)) if m else lien)
    return liens
