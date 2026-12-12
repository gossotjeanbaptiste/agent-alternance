"""PC mis en veille pendant une routine : anti-veille, connexion au modèle vérifiée (keepalive), réponse redemandée."""
import io
import json
import socket

import agent
import eveil
import lmagent
from agent import serveur


def _reponse():
    return io.BytesIO(json.dumps({"choices": [{"message": {"content": "ok"}}]}).encode())


def _sur_la_tour(monkeypatch, joignable):
    dits, bascules = [], []
    for nom, v in (("SERVEUR", "tour"), ("BASE_URL", "http://tour:1236/v1"), ("ECARTES", []), ("MOTEUR", "lmstudio")):
        monkeypatch.setattr(agent, nom, v)
    monkeypatch.setattr(agent, "say", dits.append)
    monkeypatch.setattr(agent, "_reachable", lambda url: joignable)
    monkeypatch.setattr(agent, "modele_actif", lambda: "google/gemma-4-12b-qat")
    monkeypatch.setattr(agent, "ensure_server", lambda sauf=(): bascules.append(sauf))
    return dits, bascules


def test_reponse_perdue_tour_joignable_on_lui_redemande(monkeypatch):
    dits, bascules = _sur_la_tour(monkeypatch, joignable=True)
    essais = []

    def ouvrir(req, timeout):
        essais.append(req.full_url)
        if len(essais) == 1:
            raise ConnectionResetError("connexion réinitialisée")
        return _reponse()
    monkeypatch.setattr(serveur, "ouvrir_surveille", ouvrir)
    assert agent.post_chat({"messages": []})["content"] == "ok"
    assert essais == ["http://tour:1236/v1/chat/completions"] * 2 and bascules == [] and agent.ECARTES == []
    assert any("on lui redemande" in d for d in dits)


def test_redemande_une_seule_fois_puis_bascule(monkeypatch):
    dits, bascules = _sur_la_tour(monkeypatch, joignable=True)
    essais = []

    def ouvrir(req, timeout):
        essais.append(1)
        if len(essais) <= 2:
            raise ConnectionResetError("encore perdue")
        return _reponse()
    monkeypatch.setattr(serveur, "ouvrir_surveille", ouvrir)
    assert agent.post_chat({"messages": []})["content"] == "ok"
    assert len(essais) == 3 and bascules == [("tour",)]


def test_tour_partie_bascule_tout_de_suite(monkeypatch):
    dits, bascules = _sur_la_tour(monkeypatch, joignable=False)
    essais = []

    def ouvrir(req, timeout):
        essais.append(1)
        if len(essais) == 1:
            raise TimeoutError("timed out")
        return _reponse()
    monkeypatch.setattr(serveur, "ouvrir_surveille", ouvrir)
    assert agent.post_chat({"messages": []})["content"] == "ok"
    assert len(essais) == 2 and bascules == [("tour",)]


def test_refus_du_serveur_pas_redemande(monkeypatch):
    """Une erreur HTTP (400 : requête trop longue…) n'est pas une réponse perdue : pas de « on lui redemande »."""
    dits, bascules = _sur_la_tour(monkeypatch, joignable=True)
    essais = []

    def ouvrir(req, timeout):
        essais.append(1)
        if len(essais) == 1:
            raise serveur.urllib.error.HTTPError(req.full_url, 400, "Bad Request", {}, None)
        return _reponse()
    monkeypatch.setattr(serveur, "ouvrir_surveille", ouvrir)
    assert agent.post_chat({"messages": []})["content"] == "ok"
    assert len(essais) == 2 and bascules == [("tour",)] and not any("redemande" in d for d in dits)


def test_connexion_gardee_keepalive(monkeypatch):
    poses = []

    class Prise:
        def setsockopt(self, niveau, option, valeur):
            poses.append((niveau, option, valeur))
    monkeypatch.setattr("http.client.HTTPConnection.connect", lambda self: setattr(self, "sock", Prise()))
    serveur.ConnexionGardee("tour", 1236).connect()
    assert (socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1) in poses
    if hasattr(socket, "TCP_KEEPIDLE"):
        assert (socket.IPPROTO_TCP, socket.TCP_KEEPIDLE, serveur.KEEPALIVE_S) in poses


def test_connexion_gardee_vraie_requete():
    """Vraie connexion locale (127.0.0.1) par ouvrir_surveille : la réponse arrive comme avec urlopen."""
    import threading
    from http.server import BaseHTTPRequestHandler, HTTPServer

    class Page(BaseHTTPRequestHandler):
        def do_POST(self):
            self.rfile.read(int(self.headers["Content-Length"]))
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b'{"choices": [{"message": {"content": "ok"}}]}')

        def log_message(self, *a):
            pass
    srv = HTTPServer(("127.0.0.1", 0), Page)
    threading.Thread(target=srv.handle_request, daemon=True).start()
    req = serveur.urllib.request.Request(f"http://127.0.0.1:{srv.server_port}/v1/chat/completions", data=b"{}")
    with serveur.ouvrir_surveille(req, timeout=10) as r:
        assert json.loads(r.read())["choices"][0]["message"]["content"] == "ok"
    srv.server_close()


def test_anti_veille_pose_puis_leve(monkeypatch):
    appels = []
    monkeypatch.setattr(eveil, "empecher_veille", lambda actif=True: appels.append(actif) or True)
    import reglages
    monkeypatch.setattr(reglages, "valeur", lambda cle: True)
    lmagent._garder_eveille(True)
    lmagent._garder_eveille(False)
    assert appels == [True, False]
    monkeypatch.setattr(reglages, "valeur", lambda cle: False)
    lmagent._garder_eveille(True)
    assert appels == [True, False]


def test_empecher_veille_appel_windows(monkeypatch):
    vu = []

    class Fonction:
        def __call__(self, drapeaux):
            vu.append(drapeaux)
            return 1
    import ctypes
    monkeypatch.setattr(ctypes, "WinDLL", lambda nom: type("K", (), {"SetThreadExecutionState": Fonction()})(),
                        raising=False)
    assert eveil.empecher_veille(True) and eveil.empecher_veille(False)
    assert vu == [eveil.CONTINU | eveil.SYSTEME, eveil.CONTINU]
