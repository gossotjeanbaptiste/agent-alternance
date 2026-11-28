import re
import urllib.parse
from sites import exploration


def _liens_contact(html, base):
    vus = []
    for href, texte in re.findall(r'<a\b[^>]*href=["\']([^"\'#]+)["\'][^>]*>([\s\S]{0,200}?)</a>', html, re.I):
        cible = exploration._norm(href + " " + re.sub(r"<[^>]+>", " ", texte)).replace(" ", "-")
        if any(m in cible for m in exploration.MOTS_CONTACT) and not href.startswith(("mailto:", "tel:", "javascript:")):
            url = urllib.parse.urljoin(base, href)
            if exploration._racine(url) == exploration._racine(base) and url not in vus:
                vus.append(url)
    # contact / recrutement en premier, mentions légales en dernier
    return sorted(vus, key=lambda u: next((i for i, m in enumerate(exploration.MOTS_CONTACT) if m in u.lower()), 99))
