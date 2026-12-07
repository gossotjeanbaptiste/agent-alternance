import json
import time
import formulaire_lba_chrome


def _remplir(onglet, donnees, site=False):
    """Exécute le script de remplissage dans la page ; la page peut se recharger juste après son ouverture : on
    recommence alors une fois. Renvoie le résultat du script ({} s'il n'a rien renvoyé).
    site : formulaire du site d'une entreprise (remplir_site.js, champs vides seulement)."""
    script, appel = ((formulaire_lba_chrome.REMPLIR_SITE, "lmagentRemplirSite") if site
                     else (formulaire_lba_chrome.REMPLIR, "lmagentRemplir"))
    r = {}
    for essai in range(2):
        onglet.attendre("document.readyState === 'complete'", delai=25)
        try:
            if site:   # formulaires souvent affichés par JavaScript après le chargement
                onglet.attendre("document.querySelector('input:not([type=hidden]), textarea')", delai=10)
            onglet.evaluer(script.read_text(encoding="utf-8"))
            r = onglet.evaluer(f"{appel}({json.dumps(donnees)})") or {}
            break
        except RuntimeError as e:
            if essai or "context was destroyed" not in str(e):
                raise
            time.sleep(2)
    return r
