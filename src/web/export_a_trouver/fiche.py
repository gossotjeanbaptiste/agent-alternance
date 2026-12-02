import re


def fiche(l):
    """Ce qu'on donne à l'IA pour une ligne « adresse à trouver » déjà complétée par lettres.ajouter_lettres
    (_site, _fiche_lba, _lettre) : {"ligne", "entreprise", "poste", "adresse", "siret", "activite", "site",
    "fiche_lba", "lettre"} (textes, "" si inconnu)."""
    notes = str(l.get("Notes") or "")
    siret = re.search(r"\b\d{14}\b", f"{notes} {l.get('Lien') or ''}")
    activite = re.search(r"Activité : ([^\n;|]+)", notes)
    return {"ligne": l.get("_ligne"), "entreprise": str(l.get("Entreprise") or ""), "poste": str(l.get("Poste") or ""),
            "adresse": str(l.get("Lieu") or ""), "siret": siret.group(0) if siret else "",
            "activite": activite.group(1).strip() if activite else "", "site": l.get("_site") or "",
            "fiche_lba": str(l.get("Lien") or "") if l.get("_fiche_lba") else "",
            "lettre": str(l.get("_lettre") or "").strip()}
