import csv


def _lignes_csv(donnees):
    """Lignes d'un fichier texte (CSV, export « texte séparé » d'Excel…) : UTF-8 (avec ou sans BOM) sinon encodage
    Windows ; séparateur reconnu parmi la virgule, le point-virgule, la tabulation et la barre verticale."""
    try:
        texte = donnees.decode("utf-8-sig")
    except UnicodeDecodeError:
        texte = donnees.decode("cp1252", errors="replace")
    echantillon = "\n".join(texte.splitlines()[:20])
    try:
        dialecte = csv.Sniffer().sniff(echantillon, delimiters=",;\t|")
    except csv.Error:
        dialecte = csv.excel
    return [ligne for ligne in csv.reader(texte.splitlines(), dialecte)]
