from flask import render_template
import pages


@pages.pages.route("/faq")
def faq():
    return render_template("faq.html", page="faq")
