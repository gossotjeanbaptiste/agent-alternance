def _notes(o):
    """Notes de la ligne du tableau : SIRET, activité officielle (code NAF : redonnée au modèle s'il réécrit depuis
    le tableau), site, formulaire."""
    notes = [f"SIRET {o['siret']}"] if o.get("siret") else []
    if o.get("activite"):
        notes.append(f"Activité : {o['activite']}")
    if o.get("site"):
        notes.append(f"Site : {o['site']}")
    if o.get("formulaire"):
        notes.append(f"Formulaire : {o['formulaire']}")
    return notes
