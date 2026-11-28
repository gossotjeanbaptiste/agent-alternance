import io
import zipfile
import relations


def _contenu_csv(nom, donnees):
    """Texte de Connections.csv, envoyé tel quel ou dans l'archive .zip de l'export LinkedIn. ValueError sinon."""
    if nom.lower().endswith(".zip"):
        try:
            z = zipfile.ZipFile(io.BytesIO(donnees))
        except zipfile.BadZipFile:
            raise ValueError("archive .zip illisible")
        membre = next((m for m in z.infolist() if m.filename.lower().endswith("connections.csv")), None)
        if membre is None:
            raise ValueError("pas de Connections.csv dans l'archive : demande l'export des « Relations » à LinkedIn")
        if membre.file_size > relations.TAILLE_MAX:
            raise ValueError("Connections.csv trop gros")
        donnees = z.read(membre)
    elif not nom.lower().endswith(".csv"):
        raise ValueError("envoie Connections.csv ou l'archive .zip de l'export LinkedIn")
    return donnees.decode("utf-8-sig", errors="replace")
