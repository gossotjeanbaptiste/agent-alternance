def raison(l):
    """Pourquoi l'entreprise a été écartée (colonne « Raison », sinon déduite de l'activité)."""
    if l.get("Raison"):
        return l["Raison"]
    code = f" ({l['Code NAF']})" if l.get("Code NAF") else ""
    return f"Activité hors informatique : {l.get('Activité') or 'inconnue'}{code}"
