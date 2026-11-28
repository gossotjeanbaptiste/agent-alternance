import json
import time
from chrome import session


class Onglet:
    def __init__(self, ws_url, id_cible):
        self.id = id_cible
        self.ws = session.WebSocket(ws_url)
        self._n = 0

    def commande(self, methode, **params):
        """Envoie une commande DevTools et attend sa réponse (les événements reçus entre-temps sont ignorés)."""
        self._n += 1
        n = self._n
        self.ws.envoyer(json.dumps({"id": n, "method": methode, "params": params}))
        while True:
            r = json.loads(self.ws.recevoir())
            if r.get("id") == n:
                if "error" in r:
                    raise RuntimeError(f"{methode} : {r['error'].get('message')}")
                return r.get("result", {})

    def evaluer(self, js):
        """Valeur d'une expression JavaScript dans la page (les promesses sont attendues)."""
        r = self.commande("Runtime.evaluate", expression=js, returnByValue=True, awaitPromise=True)
        if r.get("exceptionDetails"):
            d = r["exceptionDetails"]
            raise RuntimeError((d.get("exception") or {}).get("description") or d.get("text") or "erreur JavaScript")
        return (r.get("result") or {}).get("value")

    def attendre(self, js, delai=20, pas=0.5):
        """Attend que l'expression JavaScript soit vraie ; renvoie sa valeur, ou None après le délai."""
        fin = time.time() + delai
        while time.time() < fin:
            try:
                v = self.evaluer(js)
            except RuntimeError:
                v = None
            if v:
                return v
            time.sleep(pas)
        return None

    def joindre(self, selecteur, chemin):
        """Joint un fichier du PC au champ <input type=file> désigné par le sélecteur CSS."""
        racine = self.commande("DOM.getDocument", depth=-1, pierce=True)["root"]["nodeId"]
        noeud = self.commande("DOM.querySelector", nodeId=racine, selector=selecteur).get("nodeId")
        if not noeud:
            raise RuntimeError(f"champ de fichier introuvable ({selecteur})")
        self.commande("DOM.setFileInputFiles", nodeId=noeud, files=[str(chemin)])

    def montrer(self):
        """Met l'onglet au premier plan."""
        try:
            session._json(f"/json/activate/{self.id}")
        except Exception:
            pass

    def fermer(self):
        self.ws.fermer()
