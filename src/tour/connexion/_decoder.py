def _decoder(octets):
    """Sortie de la tour en texte : UTF-8 (demandé à PowerShell, connexion.UTF8), sinon page de code de la console
    Windows en français (cp850 : un programme comme shutdown.exe y écrit ses accents, « arr�t » sinon)."""
    if isinstance(octets, str) or octets is None:
        return octets or ""
    try:
        return octets.decode("utf-8")
    except UnicodeDecodeError:
        return octets.decode("cp850", errors="replace")
