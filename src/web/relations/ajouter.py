from datetime import date
import relations


def ajouter(d):
    """Relation saisie dans la page : {prenom, nom, entreprise, poste, url}. Renvoie (ok, message)."""
    v = {k: str(d.get(k) or "").strip()[:200] for k in ("prenom", "nom", "entreprise", "poste", "url")}
    if not (v["prenom"] or v["nom"]) or not v["entreprise"]:
        return False, "Indique au moins le nom de la personne et son entreprise."
    if v["url"] and not v["url"].lower().startswith(("https://www.linkedin.com/", "https://linkedin.com/")):
        return False, "Le lien doit être celui de son profil LinkedIn (https://www.linkedin.com/in/…)."
    n = relations._fusionner([{"First Name": v["prenom"], "Last Name": v["nom"], "URL": v["url"], "Company": v["entreprise"],
                     "Position": v["poste"], "Connected On": f"{date.today():%d %b %Y}"}])
    nom = f"{v['prenom']} {v['nom']}".strip()
    return (True, f"{nom} ajouté(e) à tes relations.") if n else (False, f"{nom} est déjà dans tes relations.")
