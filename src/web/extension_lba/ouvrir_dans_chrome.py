import subprocess
import extension_lba


def ouvrir_dans_chrome(lien, jeton, port, navigateur=None):
    """Ouvre la fiche dans un nouvel onglet du Chrome habituel (ou, Chrome absent, du navigateur choisi : Opera GX,
    Edge… où l'extension est installée) ; l'extension remplit le formulaire."""
    import chrome
    if navigateur:
        from chrome import navigateurs
        navigateurs.ouvrir_page(navigateur, extension_lba.adresse(lien, jeton, port))
        return
    exe = chrome.trouver_chrome()
    if not exe:
        raise chrome.ChromeIntrouvable("Google Chrome introuvable sur ce PC.")
    subprocess.Popen([str(exe), extension_lba.adresse(lien, jeton, port)], close_fds=True)
