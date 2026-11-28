import re


def texte_vers_html(t):
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return "".join(f"<p style='margin:0 0 10pt 0'>{p.replace(chr(10), '<br>')}</p>"
                   for p in re.split(r"\n\s*\n", t.strip()))
