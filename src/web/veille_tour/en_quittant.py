import veille_tour


def en_quittant(choix="veille", journal=veille_tour._journal):
    """Ferme LM Studio sur la tour puis la met en veille (choix « veille ») ou l'éteint dans DELAI_EXTINCTION s
    (« eteindre »), si tout le permet. Renvoie True si la veille ou l'arrêt a été demandé."""
    try:
        if choix not in veille_tour.CHOIX or not veille_tour.active():
            return False
        import tour                      # absent de la branche local-simple
    except ImportError:
        return False
    try:
        import routines
        if routines.en_cours():
            journal("😴 Tour laissée allumée : une routine continue et s'en sert")
            return False
        journal("🔎 La tour est-elle allumée ?")
        if not (tour.ssh_ok() or tour.ssh_lan_ok()):
            journal("   Tour déjà en veille ou éteinte : rien à faire")
            return False
        if tour.gpu_occupe(log=journal):
            journal("😴 Tour laissée allumée : sa carte graphique est occupée (quelqu'un s'en sert)")
            return False
        veille_tour._fermer_lmstudio(tour, journal)
        if choix == "eteindre":
            journal(f"⏻ Extinction de la tour dans {veille_tour.DELAI_EXTINCTION} s...")
            return bool(tour.eteindre(delai=veille_tour.DELAI_EXTINCTION, log=journal))
        journal("😴 Mise en veille de la tour...")
        return bool(tour.veille(log=journal))
    except Exception as e:
        journal(f"⚠️ Veille ou extinction de la tour impossible : {e}")
        return False
