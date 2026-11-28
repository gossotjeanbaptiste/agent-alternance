import commun


def lire_profil():
    f = commun.donnees.chemin("profil.md")
    return f.read_text(encoding="utf-8") if f.exists() else ""
