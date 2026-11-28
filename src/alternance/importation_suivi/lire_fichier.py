import io
import zipfile
import importation_suivi


def lire_fichier(nom, donnees):
    """Lignes du fichier envoyé, quel que soit son format (reconnu par son contenu, puis par son extension).
    Lève ValueError avec un message lisible si le fichier ne peut pas être lu."""
    ext = str(nom or "").lower().rsplit(".", 1)[-1]
    if not donnees:
        raise ValueError("le fichier est vide")
    if donnees[:8] == b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1":
        raise ValueError("ancien format Excel (.xls) : ouvre-le dans Excel ou LibreOffice et enregistre-le en .xlsx "
                         "(ou en .csv), puis importe ce fichier")
    try:
        if zipfile.is_zipfile(io.BytesIO(donnees)):
            with zipfile.ZipFile(io.BytesIO(donnees)) as z:
                contenu = set(z.namelist())
            if "content.xml" in contenu:
                return importation_suivi._lignes_ods(donnees)
            if any(n.startswith("xl/") for n in contenu):
                return importation_suivi._lignes_xlsx(donnees)
            raise ValueError("archive inconnue (ni Excel ni OpenDocument)")
        if ext == "json" or donnees.lstrip()[:1] in (b"[", b"{"):
            return importation_suivi._lignes_json(donnees)
        return importation_suivi._lignes_csv(donnees)
    except ValueError:
        raise
    except Exception as e:
        raise ValueError(f"fichier illisible ({type(e).__name__} : {e})") from e
