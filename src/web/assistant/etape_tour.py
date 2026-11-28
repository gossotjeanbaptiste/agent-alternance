import assistant


# --- étapes ---------------------------------------------------------------------------------------
def etape_tour(d):
    if not d.get("utiliser"):
        assistant._ecrire_agent({"utiliser_tour": False, "serveurs": [{"nom": "ce PC", "url": "local"}]})
        return True, "L'IA tournera sur ce PC."
    url = str(d.get("url") or "").strip().rstrip("/")
    if not url.startswith("http"):
        return False, "Indique l'adresse du serveur LM Studio de la tour (ex. http://nom-de-la-tour:1236/v1)."
    assistant._ecrire_agent({"utiliser_tour": True, "serveurs": [{"nom": "tour", "url": url, "reveil": True},
                                                       {"nom": "ce PC", "url": "local"}],
                   "tour.url_lmstudio": url, "tour.mac": str(d.get("mac") or "").strip(),
                   "tour.ssh": str(d.get("ssh") or "").strip()})
    return True, "Tour enregistrée (ce PC sert de secours). Détails dans Paramètres et docs/GUIDE_TOUR.md."
