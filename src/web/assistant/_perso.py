def _perso(base):
    """Dossier des fichiers personnels d'une installation lancée depuis le code : perso/, ou la racine (avant)."""
    return base / "perso" if (base / "perso" / "config.json").exists() or (base / "perso").is_dir() else base
