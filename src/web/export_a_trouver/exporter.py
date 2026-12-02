from datetime import date
import export_a_trouver


def exporter(format_="md"):
    """(contenu, type MIME, nom du fichier) de l'export au format demandé (md, json ou csv ; inconnu : md)."""
    if format_ not in export_a_trouver.FORMATS:
        format_ = "md"
    fiches, erreur = export_a_trouver.entreprises()
    ecrire = {"md": export_a_trouver.en_markdown, "json": export_a_trouver.en_json, "csv": export_a_trouver.en_csv}
    mime, ext = export_a_trouver.FORMATS[format_]
    return ecrire[format_](fiches, erreur), mime, f"adresses_a_trouver_{date.today():%Y-%m-%d}.{ext}"
