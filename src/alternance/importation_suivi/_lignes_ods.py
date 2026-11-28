import io
import xml.etree.ElementTree as ET
import zipfile

T = "{urn:oasis:names:tc:opendocument:xmlns:table:1.0}"
X = "{urn:oasis:names:tc:opendocument:xmlns:text:1.0}"
O = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"


def _lignes_ods(donnees):
    """Lignes de la première feuille d'un classeur OpenDocument (.ods : LibreOffice, export Google Sheets). Les
    cases répétées (number-columns-repeated) sont dépliées, sans les longues suites vides de fin de ligne."""
    with zipfile.ZipFile(io.BytesIO(donnees)) as z:
        racine = ET.fromstring(z.read("content.xml"))
    table = next(racine.iter(f"{T}table"), None)
    lignes = []
    for tr in ([] if table is None else table.iter(f"{T}table-row")):
        ligne = []
        for tc in tr.findall(f"{T}table-cell") + tr.findall(f"{T}covered-table-cell"):
            n = min(int(tc.get(f"{T}number-columns-repeated", "1")), 200)
            valeur = tc.get(f"{O}date-value") or "\n".join("".join(p.itertext()) for p in tc.findall(f"{X}p"))
            ligne += [valeur] * n
        while ligne and not str(ligne[-1]).strip():
            ligne.pop()
        lignes.append(ligne)
    return lignes
