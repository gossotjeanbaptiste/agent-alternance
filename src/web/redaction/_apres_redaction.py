import redaction


def _apres_redaction():
    """Après une rédaction, réussie ou non : modèle déchargé, lettres à relire, verrou libéré."""
    import agent
    import lettres
    import postuler
    try:
        agent.liberer_modele()            # sinon le modèle resterait chargé tant que l'interface tourne
    except Exception:
        pass
    postuler.preparer_modele.pret = False
    lettres.CACHE["quand"] = 0            # la page relira les lettres
    redaction.VERROU.release()
