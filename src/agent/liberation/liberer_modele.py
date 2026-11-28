import agent
from agent import liberation


def liberer_modele():
    """Décharge les modèles chargés par le script (appelé automatiquement à la fin).
    Dans une boucle de passages, seul le dernier passage referme (voir src/boucle/)."""
    liberation._reprendre_boucle()
    if liberation._garder_pour_le_passage_suivant():
        return
    while agent.A_DECHARGER:
        genre, nom, base, inst = agent.A_DECHARGER.pop()
        try:
            if genre == "distant":
                agent._api(base, "POST", "/api/v1/models/unload", {"instance_id": inst}, timeout=60)
            else:
                agent._lms("unload", inst)
            agent.log(f"🧹 Modèle déchargé de {nom} (mémoire de la carte graphique libérée)")
            print(f"🧹 Modèle déchargé de {nom}")
        except Exception as e:
            agent.log(f"⚠️ Déchargement impossible sur {nom} : {e}")
    try:
        agent.npu.arreter()                  # OpenVINO (NPU), s'il a été lancé par le script
    except Exception as e:
        agent.log(f"⚠️ Arrêt d'OpenVINO impossible : {e}")
    agent.fermer_lmstudio()
    agent.remettre_tour_en_veille()
