import re
import mails


def verifier_adresses(texte):
    """Saisie d'une ou plusieurs adresses (interface) : (case « Email » à enregistrer, morceaux invalides)."""
    morceaux = [m for m in re.split(r"[;,\s]+", str(texte or "").strip()) if m]
    return mails.joindre(mails.adresses(texte)), [m for m in morceaux if not mails.est_adresse(m)]
