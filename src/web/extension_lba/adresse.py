def adresse(lien, jeton, port):
    """Adresse de la fiche avec le jeton que l'extension lit (puis efface)."""
    return f"{lien.split('#')[0]}#lmagent={port}.{jeton}"
