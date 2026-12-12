from rapport import contexte_ia


def _envoyees(t):
    """Les candidatures envoyées sur la période, les plus récentes d'abord, plafonnées (le total est déjà dans le bilan) :
    sans plafond, des centaines d'envois dépassaient la mémoire du modèle et la tour refusait la demande (400)."""
    envoyees = sorted(t["liste_envoyees"], key=lambda l: l["Date envoi"], reverse=True)
    if not envoyees:
        return []
    lignes = ["", f"--- Candidatures envoyées sur la période ({len(envoyees)}, les plus récentes d'abord) ---"]
    for l in envoyees[:contexte_ia.MAX_LIGNES]:
        poste = f" — {l['Poste']}" if l.get("Poste") else ""
        lignes.append(f"- {contexte_ia._d(l['Date envoi'])} {l.get('Entreprise') or '?'}{poste} : {l.get('Statut') or ''}")
    if len(envoyees) > contexte_ia.MAX_LIGNES:
        lignes.append(f"- … et {len(envoyees) - contexte_ia.MAX_LIGNES} autre(s)")
    return lignes
