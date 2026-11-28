import json
import time
import formulaire_lba_chrome


def _remplir(onglet, donnees):
    """Exécute le script de remplissage dans la page ; la page peut se recharger juste après son ouverture : on
    recommence alors une fois. Renvoie le résultat du script ({} s'il n'a rien renvoyé)."""
    r = {}
    for essai in range(2):
        onglet.attendre("document.readyState === 'complete'", delai=25)
        try:
            onglet.evaluer(formulaire_lba_chrome.REMPLIR.read_text(encoding="utf-8"))
            r = onglet.evaluer(f"lmagentRemplir({json.dumps(donnees)})") or {}
            break
        except RuntimeError as e:
            if essai or "context was destroyed" not in str(e):
                raise
            time.sleep(2)
    return r
