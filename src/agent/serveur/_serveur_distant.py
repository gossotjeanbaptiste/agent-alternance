import agent


def _serveur_distant(s):
    """URL du serveur distant s (la tour), réveillée si besoin ; None s'il est injoignable ou occupé."""
    url = s["url"].rstrip("/")
    if s.get("reveil"):
        try:
            import tour
            # Tour allumée et carte graphique déjà prise (jeu…) : on n'y touche pas du tout.
            allumee = agent._reachable(url) or tour.ssh_ok() or tour.ssh_lan_ok()
            if allumee and tour.gpu_occupe(log=agent.say):
                return None
        except Exception as e:
            agent.say(f"   ⚠️ Vérification de la tour impossible : {e}")
        if not agent._reachable(url):
            try:
                import tour
                agent.TOUR_REVEILLEE = tour.reveiller(log=agent.say) or agent.TOUR_REVEILLEE
            except Exception as e:
                agent.say(f"   ⚠️ Réveil de la tour impossible : {e}")
    if not agent._reachable(url):
        agent.say(f"   {s['nom']} injoignable ({s['url']}), on passe au suivant")
        return None
    agent._charger_distant(s["nom"], url)
    return url
