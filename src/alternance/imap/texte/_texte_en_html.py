import html
import re


def _texte_en_html(msg):
    """Corps HTML du mail d'origine s'il existe (rendu fidèle), sinon son texte."""
    try:
        partie = msg.get_body(preferencelist=("html", "plain"))
        contenu = partie.get_content()
        if partie.get_content_type() == "text/html":
            return re.sub(r"(?is)^.*?<body[^>]*>|</body>.*$", "", contenu)
        return html.escape(contenu).replace("\n", "<br>")
    except Exception:
        return ""
