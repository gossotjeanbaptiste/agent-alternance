from flask import render_template
import pages


@pages.pages.route("/ecartees")
def ecartees():
    import ecartees as e
    return render_template("ecartees.html", page="ecartees", g=e.lire())
