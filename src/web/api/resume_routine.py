from flask import jsonify
import routines
import api


@api.api.get("/routine/resume")
def resume_routine():
    """Lu par toutes les pages (app.js) : notification « routine terminée »."""
    r = jsonify(routines.resume())
    r.headers["Cache-Control"] = "no-store"
    return r
