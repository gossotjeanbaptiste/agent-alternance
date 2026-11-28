def annexe(envoyees):
    """Annexe du rapport pour l'école : les candidatures envoyées de la période, d'après le tableau (Markdown)."""
    if not envoyees:
        return "## Annexe : entreprises contactées\n\nAucune candidature envoyée sur la période."
    lignes = ["## Annexe : entreprises contactées", "",
              f"{len(envoyees)} candidature(s) envoyée(s) sur la période (date d'envoi, entreprise, poste, lieu, "
              "suite donnée) :", ""]
    for l in sorted(envoyees, key=lambda x: x["Date envoi"]):
        morceaux = [f"{l['Date envoi']:%d/%m/%Y}", f"**{l.get('Entreprise') or '?'}**"]
        morceaux += [str(l[c]) for c in ("Poste", "Lieu") if l.get(c)]
        morceaux.append(str(l.get("Statut") or ""))
        lignes.append("- " + " — ".join(m for m in morceaux if m))
    return "\n".join(lignes)
