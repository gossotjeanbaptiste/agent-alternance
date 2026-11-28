import html as html_lib
import re
from sites import exploration


def _adresses(html, dom):
    t = html_lib.unescape(html)
    t = re.sub(r"\s*[\[\(\{]\s*(at|arobase)\s*[\]\)\}]\s*", "@", t, flags=re.I)
    t = re.sub(r"\s*[\[\(\{]\s*(dot|point)\s*[\]\)\}]\s*", ".", t, flags=re.I)
    trouvees = re.findall(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", t)
    for code in re.findall(r'data-cfemail="([0-9a-f]+)"', html):
        try:
            trouvees.append(exploration._cloudflare(code))
        except Exception:
            pass
    res = []
    for m in trouvees:
        m = m.lower().strip(".")
        d = exploration.domaine(m)
        if (re.search(r"\.(png|jpe?g|gif|svg|webp|css|js)$", m) or "sentry" in d or "example" in d
                or not re.search(r"\.[a-z]{2,}$", d)):  # « search@0.0.206 » : pas une vraie adresse
            continue
        if d.endswith(dom) or dom.endswith(d) or d in exploration.GRAND_PUBLIC:
            res.append(m)
    return res
