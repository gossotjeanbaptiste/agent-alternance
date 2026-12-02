from flask import Response
from flask import request
import api


@api.api.get("/a_trouver/export")
def exporter_a_trouver():
    """« 🤖 Exporter pour une IA » (page À postuler) : fichier des candidatures « adresse à trouver » à télécharger
    (?format=md, json ou csv). Lecture seule : rien n'est modifié ni envoyé."""
    import export_a_trouver
    contenu, mime, nom = export_a_trouver.exporter(request.args.get("format", "md"))
    return Response(contenu, mimetype=mime, headers={"Content-Disposition": f'attachment; filename="{nom}"',
                                                     "Cache-Control": "no-store"})
