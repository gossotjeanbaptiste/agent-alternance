import agent
from agent import serveur


def _charger_distant(nom, url):
    """Charge le modèle sur un PC distant (la tour) via l'API REST de LM Studio. Une connexion coupée (LM Studio
    qui vient de s'ouvrir et n'est pas encore prêt) est réessayée après quelques secondes."""
    base = url[:-3] if url.endswith("/v1") else url
    for essai in range(1, serveur.ESSAIS_CHARGEMENT + 1):
        try:
            inst = serveur._charger_une_fois(nom, base)
        except (serveur.urllib.error.URLError, ConnectionError, TimeoutError) as e:
            if essai < serveur.ESSAIS_CHARGEMENT:
                agent.say(f"   ⏳ {nom} pas encore prêt ({e}) : nouvel essai dans {serveur.ATTENTE_CHARGEMENT_S} s")
                serveur.time.sleep(serveur.ATTENTE_CHARGEMENT_S)
                continue
            agent.say(f"   ⚠️ Chargement explicite impossible sur {nom} ({e}) : chargement automatique à la première demande")
            return
        except Exception as e:
            agent.say(f"   ⚠️ Chargement explicite impossible sur {nom} ({e}) : chargement automatique à la première demande")
            return
        if agent.CONFIG.get("decharger_a_la_fin", True):
            agent.A_DECHARGER.append(("distant", nom, base, inst))
        return
