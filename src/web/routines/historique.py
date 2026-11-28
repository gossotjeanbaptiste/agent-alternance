import routines


def historique(n=15):
    if not routines.LOGS.exists():
        return []
    return [{"nom": f.name, "libelle": routines.libelle_lancement(f.name), "taille": f.stat().st_size}
            for f in sorted(routines.LOGS.glob("web_*.txt"), reverse=True)[:n]]
