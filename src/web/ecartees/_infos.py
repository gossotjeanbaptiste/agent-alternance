def _infos(l):
    morceaux = [f"Activité : {l['Activité']}" if l.get("Activité") else "",
                f"SIRET {l['SIRET']}" if l.get("SIRET") else "",
                "Écartée par le filtre d'activité, candidature demandée quand même"]
    return " | ".join(m for m in morceaux if m)
