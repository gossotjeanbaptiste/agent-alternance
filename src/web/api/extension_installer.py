from flask import jsonify
import api


@api.api.post("/extension_installer")
def extension_installer():
    """Aide à l'installation de l'extension : ouvre son dossier et la page des extensions de Chrome
    (Chrome absent : du navigateur par défaut s'il est bâti sur Chromium, Opera GX, Edge…)."""
    import subprocess
    import chrome
    import extension_lba
    from chrome import navigateurs
    dossier = extension_lba.dossier_extension()
    exe, nom, page = chrome.trouver_chrome(), "Chrome", "chrome://extensions"
    if not exe:
        cle = navigateurs.pour_extension()
        if not cle:
            return jsonify(ok=False, message="Ni Chrome ni Edge, Brave, Opera… sur ce PC : l'extension ne peut pas "
                                             "être installée."), 400
        exe, nom, page = navigateurs.chemin(cle), navigateurs.nom(cle), navigateurs.page_extensions(cle)
    subprocess.Popen([str(exe), page], close_fds=True)
    return jsonify(ok=True, dossier=str(dossier),
                   message=f"Page des extensions ouverte dans {nom}, chemin du dossier copié : active « Mode développeur », "
                           "clique « Charger l'extension non empaquetée », colle le chemin (Ctrl+V) et valide.")
