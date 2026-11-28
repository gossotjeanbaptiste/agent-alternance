import re
import pays


def verdict(url, textes, lieu=""):
    """(en France ?, raison) pour le site url d'après le texte de ses pages (liste de chaînes)."""
    pays_site = pays.pays_de_l_extension(url)
    if pays_site == "France":
        return True, f"extension .{pays.extension(url)}"
    if pays_site:
        return False, f"site d'un autre pays ({pays_site}, .{pays.extension(url)})"
    texte = " ".join(re.sub(r"<[^>]+>", " ", t or "") for t in textes)
    preuves = pays.preuves_francaises(texte, lieu)
    if preuves:
        return True, ", ".join(preuves)
    etrangers = pays.indices_etrangers(texte)
    return False, ("aucune preuve d'une adresse en France" +
                   (f" (indices : {', '.join(etrangers)})" if etrangers else ""))
