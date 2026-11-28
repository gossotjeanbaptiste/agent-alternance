import pays


def pays_de_l_extension(url):
    """« France », le nom d'un autre pays, ou "" (extension neutre : il faut regarder le contenu)."""
    ext = pays.extension(url)
    if ext in pays.TLD_FRANCE:
        return "France"
    if len(ext) == 2 and ext not in pays.DEUX_LETTRES_NEUTRES:
        return pays.PAYS.get(ext, f"pays « .{ext} »")
    return ""
