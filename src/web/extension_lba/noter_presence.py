import extension_lba


def noter_presence(origine):
    """L'extension se signale (installation, démarrage de Chrome) : rien n'est échangé, l'heure est seulement notée
    pour que la page À postuler dise « installée ». Vrai si c'est bien l'extension LMAgent."""
    if origine != extension_lba.ORIGINE:
        return False
    f = extension_lba._fichier_presence()
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(extension_lba.time.strftime("%Y-%m-%d %H:%M"), encoding="utf-8")
    return True
