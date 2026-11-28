"""Ce PC fait tourner le modèle, en essayant dans l'ordre (réglage « ordre_ce_pc ») :
    carte_dediee    carte graphique dédiée NVIDIA / AMD / Intel Arc (LM Studio : CUDA ou Vulkan)
    npu             NPU Intel des Core Ultra (OpenVINO Model Server : la carte graphique et le processeur restent
                    libres, le PC reste utilisable pendant une routine)
    carte_integree  carte graphique du processeur (LM Studio : Vulkan)
    processeur      processeur seul (LM Studio : moteur CPU, aucune couche sur une carte graphique)
Un niveau absent de ce PC est sauté ; un niveau qui échoue (moteur manquant, chargement impossible) passe la main
au suivant. Identique sur les deux branches : la partie propre à chacune (ouvrir LM Studio) est agent._lmstudio_demarre."""

ORDRE = ["carte_dediee", "npu", "carte_integree", "processeur"]

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par agent.local.nom
from .niveaux import niveaux  # noqa: E402,F401
from .famille import famille  # noqa: E402,F401
from .demarrer import demarrer  # noqa: E402,F401
from ._lmstudio import _lmstudio  # noqa: E402,F401
