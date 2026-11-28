from flask import render_template
from flask import request
import routines
import pages


@pages.pages.route("/journal")
def journal():
    tous = list(pages.LOGS.glob("*.log")) if pages.LOGS.exists() else []
    # journaux du jour (AAAA-MM-JJ.log) du plus récent au plus ancien, puis les autres (ovms.log…)
    fichiers = (sorted((f for f in tous if f.name[:4].isdigit()), reverse=True)
                + sorted((f for f in tous if not f.name[:4].isdigit()), key=lambda f: f.name))
    choisi = request.args.get("f") or (fichiers[0].name if fichiers else None)
    f = routines.fichier_du_journal(choisi) if choisi else None
    return render_template("journal.html", page="journal", fichiers=[x.name for x in fichiers],
                           choisi=choisi, contenu=routines.fin_de_fichier(f, 3000) if f else "")   # toute la journée (ou presque)
