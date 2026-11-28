from chrome import navigateurs


def ouvrir_page(cle, url):
    """Ouvre url dans le navigateur cle (sans pilotage) ; navigateur par défaut si cle est inconnu ou absent."""
    exe = navigateurs.chemin(cle) if cle != navigateurs.DEFAUT else None
    if exe:
        navigateurs.subprocess.Popen([str(exe), url], close_fds=True)
    else:
        navigateurs.webbrowser.open(url)
