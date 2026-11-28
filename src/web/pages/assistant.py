from flask import render_template
import pages


@pages.pages.route("/assistant")
def assistant():
    """Assistant de premier lancement (aussi accessible ensuite pour tout revoir)."""
    import assistant as a
    import reglages_web  # noqa: F401
    return render_template("assistant.html", page="assistant", e=a.etat(), a_faire=a.a_faire())
