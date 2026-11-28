from chrome import session


def ouvrir(url, exe=None, profil="chrome"):
    """Ouvre url dans un nouvel onglet du Chrome de LMAgent (lancé si besoin) ; renvoie l'onglet piloté.
    exe, profil : un autre navigateur bâti sur Chromium (Chrome absent du PC)."""
    if not session._chrome_pret():
        session._lancer(exe, profil)
    cible = session._json(f"/json/new?{url.replace('#', '%23')}", methode="PUT")   # sinon la partie après # se perd
    return session.Onglet(cible["webSocketDebuggerUrl"], cible["id"])
