from flask import render_template
from flask import request
import pages


@pages.pages.route("/rapport")
def page_rapport():
    import rapport
    rapport_ia, rapport_md = rapport.ia, rapport.rendu
    r = rapport.generer(request.args)
    enregistres = rapport_ia.liste()
    ia = request.args.get("ia") or (enregistres[0]["nom"] if enregistres else "")
    ia_texte = rapport_ia.lire(ia)
    return render_template("rapport.html", page="rapport", r=r, periodes=rapport.PERIODES, disques=rapport.disques(r, __import__('tableau').STATUTS),
                           texte=rapport.texte(r, details=False), enregistres=enregistres,
                           ia=ia if ia_texte else "", ia_texte=ia_texte, ia_infos=rapport_ia.decrire(ia) if ia_texte else None,
                           ia_html=rapport_md.en_html(ia_texte), ia_etat=rapport_ia.ETAT)
