import assistant


# --- étapes ---------------------------------------------------------------------------------------
def etape_tour(d):
    modele = str(d.get("modele") or "").strip()
    if not d.get("utiliser"):
        modifs = {"utiliser_tour": False, "serveurs": [{"nom": "ce PC", "url": "local"}]}
        if modele:   # tout sur ce PC : un seul modèle
            modifs.update(modele=modele, modele_ce_pc="")
        assistant._ecrire_agent(modifs)
        return True, "L'IA tournera sur ce PC" + (f" avec {modele}." if modele else ".")
    url = str(d.get("url") or "").strip().rstrip("/")
    if not url.startswith("http"):
        return False, "Indique l'adresse du serveur LM Studio de la tour (ex. http://nom-de-la-tour:1236/v1)."
    modifs = {"utiliser_tour": True, "serveurs": [{"nom": "tour", "url": url, "reveil": True},
                                                 {"nom": "ce PC", "url": "local"}],
              "tour.url_lmstudio": url, "tour.mac": str(d.get("mac") or "").strip(),
              "tour.ssh": str(d.get("ssh") or "").strip()}
    if modele:   # le modèle de la tour (« modele ») ne change pas
        modifs["modele_ce_pc"] = modele
    assistant._ecrire_agent(modifs)
    return True, "Tour enregistrée (ce PC sert de secours). Détails dans Paramètres et docs/GUIDE_TOUR.md."
