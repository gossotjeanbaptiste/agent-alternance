def lire_signature_html(f):
    """Contenu d'un fichier de signature (Outlook l'écrit en UTF-8 ou en windows-1252), sans ses balises de page.

    Une balise « <meta … charset=…> » collée au milieu d'un mail fait relire TOUT le mail dans le mauvais
    encodage par Outlook (lettre comprise : « �tudiant ») : on garde seulement le contenu de la signature.
    """
    import re
    b = f.read_bytes()
    try:
        texte = b.decode("utf-8-sig")
    except UnicodeDecodeError:
        texte = b.decode("cp1252", errors="replace")
    corps = re.search(r"<body[^>]*>(.*?)(?:</body>|$)", texte, flags=re.S | re.I)
    if corps:
        texte = corps.group(1)
    texte = re.sub(r"<head\b.*?</head>|<title\b.*?</title>", "", texte, flags=re.S | re.I)
    return re.sub(r"<!doctype[^>]*>|<meta\b[^>]*>|</?(?:html|head|body)\b[^>]*>", "", texte, flags=re.I).strip()
