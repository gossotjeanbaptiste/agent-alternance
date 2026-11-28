import html
import re


def _texte(msg):
    """Texte d'un mail : la partie texte si elle existe, sinon le HTML sans balises."""
    partie_texte, page = "", ""
    for part in (msg.walk() if msg.is_multipart() else [msg]):
        if part.get_content_disposition() == "attachment":
            continue
        try:
            contenu = part.get_payload(decode=True)
            if contenu is None:
                continue
            contenu = contenu.decode(part.get_content_charset() or "utf-8", errors="replace")
        except Exception:
            continue
        if part.get_content_type() == "text/plain" and not partie_texte:
            partie_texte = contenu
        elif part.get_content_type() == "text/html" and not page:
            page = contenu
    if partie_texte:
        return partie_texte
    page = re.sub(r"(?is)<(script|style).*?</\1>", "", page)
    page = re.sub(r"(?i)<br\s*/?>|</p>|</div>", "\n", page)
    return html.unescape(re.sub(r"<[^>]+>", "", page))
