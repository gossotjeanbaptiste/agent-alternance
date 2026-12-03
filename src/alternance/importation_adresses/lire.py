import importation_adresses


def lire(nom, donnees):
    """Lignes du fichier envoyé : tableau Markdown (fichier .md / .txt, ou texte qui en contient un, comme la réponse
    d'un chat d'IA), sinon tout format lu par l'import d'un tableau de suivi (CSV, Excel, OpenDocument, JSON).
    Lève ValueError avec un message lisible si le fichier ne peut pas être lu."""
    ext = str(nom or "").lower().rsplit(".", 1)[-1]
    if donnees and ext in ("md", "markdown", "txt"):
        try:
            texte = donnees.decode("utf-8-sig")
        except UnicodeDecodeError:
            texte = donnees.decode("cp1252", errors="replace")
        lignes = importation_adresses._lignes_markdown(texte)
        if lignes:
            return lignes
    return importation_adresses.importation_suivi.lire_fichier(nom, donnees)
