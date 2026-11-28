from html import escape
from markupsafe import Markup
import re
from rapport import rendu


def en_html(md):
    html, liste = [], False
    for ligne in (md or "").splitlines():
        brut = ligne.strip()
        t = rendu._en_ligne(escape(brut, quote=False))
        puce = re.match(r"^([-*•]|\d+[.)])\s+(.*)", t)
        if liste and not puce:
            html.append("</ul>")
            liste = False
        if not brut or re.fullmatch(r"[-*_]{3,}", brut):
            continue
        if (titre := re.match(r"^(#{1,4})\s*(.*)", t)):
            niveau = min(len(titre.group(1)) + 1, 4)       # « # » -> h2 (le h1 est celui de la page)
            html.append(f"<h{niveau}>{titre.group(2)}</h{niveau}>")
        elif puce:
            if not liste:
                html.append("<ul>")
                liste = True
            html.append(f"<li>{puce.group(2)}</li>")
        else:
            html.append(f"<p>{t}</p>")
    if liste:
        html.append("</ul>")
    return Markup("\n".join(html))
