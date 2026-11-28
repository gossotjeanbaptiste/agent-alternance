from collections import Counter


def vide():
    return {"jours": 0, "routines": Counter(), "minutes": 0, "candidatures": 0, "lettres": 0,
            "relances_brouillon": 0, "envois_vus": 0, "relances_vues": 0,
            "reponses": Counter(), "machines": Counter(), "problemes": [], "essais": 0}
