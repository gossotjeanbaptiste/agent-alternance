import socket
from tour import reseau


def wake_on_lan():
    mac = reseau.T["mac"].replace(":", "").replace("-", "")
    if len(mac) != 12:
        raise ValueError("Adresse MAC de la tour absente ou invalide dans config.json (rubrique « tour »)")
    paquet = bytes.fromhex("FF" * 6 + mac * 16)
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
        # 1) sur le réseau local (marche quand le ThinkPad est chez toi)
        for cible in {reseau.T["broadcast"], "255.255.255.255"}:
            for port in (9, 7):
                try:
                    s.sendto(paquet, (cible, port))
                except OSError:
                    pass
        # 2) vers ta box par Internet : elle relaie le réveil vers la tour (marche de partout)
        wi = reseau.T.get("wol_internet") or {}
        if wi.get("hote"):
            for port in wi.get("ports", [9]):
                try:
                    s.sendto(paquet, (wi["hote"], int(port)))
                except OSError:
                    pass
