from flask import abort
from flask import render_template
import tour_web
import pages


@pages.pages.route("/tour")
def tour():
    if not tour_web.disponible():
        abort(404)
    return render_template("tour.html", page="tour")
