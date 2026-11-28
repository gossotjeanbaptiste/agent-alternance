import tour


def lmstudio_ouvert_tour():
    """L'appli LM Studio tourne-t-elle sur la tour ?"""
    r = tour.ps_distant("if (Get-Process Bionic -ErrorAction SilentlyContinue) { 'OUI' } else { 'NON' }", timeout=30)
    return bool(r) and "OUI" in r.stdout
