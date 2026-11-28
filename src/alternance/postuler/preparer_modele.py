def preparer_modele():
    import agent
    if not getattr(preparer_modele, "pret", False):
        agent.ensure_server()
        preparer_modele.pret = True
