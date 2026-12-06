import agent
import os


def _serveurs_a_essayer():
    """Serveurs dans l'ordre : LMSTUDIO_URL, ceux de config.json (sans la tour si elle n'est pas utilisée), ce PC
    en dernier recours. « ce PC » est remplacé par ses niveaux (carte dédiée, NPU, carte du processeur, processeur),
    cherchés seulement quand on en arrive là."""
    liste = list(agent.CONFIG.get("serveurs") or [])
    if not agent.utiliser_tour():  # pas de deuxième PC : uniquement ce PC (aucun réveil, aucune attente)
        liste = [s for s in liste if s.get("url") == "local"]
    if os.environ.get("LMSTUDIO_URL"):
        liste.insert(0, {"nom": "LMSTUDIO_URL", "url": os.environ["LMSTUDIO_URL"]})
    if not any(s.get("url") == "local" for s in liste):
        liste.append({"nom": "ce PC", "url": "local"})
    for s in liste:
        if s.get("url") == "local":
            yield from ({**s, "nom": nom, "niveau": n, "modele": agent.CONFIG.get("modele_ce_pc") or s.get("modele")} for n, nom in agent.niveaux_locaux())
        else:
            yield s
