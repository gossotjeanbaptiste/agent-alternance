import veille_tour


def en_quittant(journal=veille_tour._journal):
    """Ferme LM Studio sur la tour et la met en veille si tout le permet. Renvoie True si la veille a été demandée."""
    try:
        if not veille_tour.active():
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
        journal("😴 Mise en veille de la tour...")
        return bool(tour.veille(log=journal))
    except Exception as e:
        journal(f"⚠️ Mise en veille de la tour impossible : {e}")
        return False
