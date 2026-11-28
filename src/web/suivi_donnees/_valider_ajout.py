from datetime import date
import suivi_donnees


def _valider_ajout(d):
    """Champs du formulaire « Ajouter une candidature » vérifiés : (vals, statut, envoi, None),
    ou (None, None, None, message) au premier problème."""
    import re
    from mails import verifier_adresses
    from tableau import STATUTS
    vals = {c: str(d.get(c) or "").strip() for c in suivi_donnees.CHAMPS_AJOUT}
    if not vals["Entreprise"]:
        return None, None, None, "Indique au moins le nom de l'entreprise."
    statut = str(d.get("Statut") or "").strip()
    if statut not in STATUTS:
        return None, None, None, "Statut inconnu."
    vals["Email"], invalides = verifier_adresses(vals["Email"])     # une ou plusieurs adresses (« a; b »)
    if invalides:
        return None, None, None, f"Adresse mail invalide : {', '.join(invalides)}"
    envoi = None
    if d.get("Date envoi"):
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(d["Date envoi"])):
            return None, None, None, "Date d'envoi invalide."
        envoi = date.fromisoformat(str(d["Date envoi"]))
    return vals, statut, envoi, None
