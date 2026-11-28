def commande(nom, essai=False, fois=1, depuis=None):
    """lmagent --routine <nom> [--fois N] [--essai] : l'exe dans la version installée, python lmagent.py sinon.
    La boucle des passages tourne dans ce processus séparé : elle continue même si l'interface est arrêtée."""
    import lmagent
    return (lmagent.commande_soi() + ["--routine", nom, "--fois", str(fois)] + (["--essai"] if essai else [])
            + (["--depuis", depuis.isoformat()] if depuis else []))
