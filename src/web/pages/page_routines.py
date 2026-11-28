from flask import render_template
import routines
import pages


@pages.pages.route("/routines")
def page_routines():
    return render_template("routines.html", page="routines", historique=routines.historique())
