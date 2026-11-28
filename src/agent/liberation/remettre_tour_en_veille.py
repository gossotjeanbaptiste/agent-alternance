import agent


def remettre_tour_en_veille():
    """Rendort la tour, mais seulement si c'est le script qui l'a réveillée
    (si tu l'utilisais déjà, on n'y touche pas)."""
    if not agent.TOUR_REVEILLEE or not agent.CONFIG.get("tour", {}).get("veille_apres", False):
        return
    agent.TOUR_REVEILLEE = False
    try:
        import tour
        agent.say("😴 Remise en veille de la tour...")
        tour.veille(log=agent.say)
    except Exception as e:
        agent.log(f"⚠️ Remise en veille impossible : {e}")
