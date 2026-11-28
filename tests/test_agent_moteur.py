"""Choix du moteur de LM Studio (src/agent/moteur/) : CUDA le plus récent pour NVIDIA, Vulkan pour AMD / Intel,
processeur sinon ; le réglage « gpu » impose la famille. La commande lms est simulée."""
from types import SimpleNamespace

import pytest

import agent

INSTALLES = """\
  llama.cpp-win-x86_64-nvidia-cuda12-avx2@1.40.0   ✓
  llama.cpp-win-x86_64-nvidia-cuda13-avx2@1.30.0
  llama.cpp-win-x86_64-vulkan-avx2@1.52.0
  llama.cpp-win-x86_64-vulkan-avx2@1.48.0
  llama.cpp-win-x86_64-avx2@1.52.0
"""
DISPONIBLES = "llama.cpp-win-x86_64-nvidia-cuda12-avx2\nllama.cpp-win-x86_64-nvidia-cuda13-avx2\n"


@pytest.fixture
def lms(monkeypatch):
    """lms simulé : moteurs installés, moteurs disponibles, modèle chargé ou non ; appels et messages notés."""
    vu = {"appels": [], "messages": [], "installes": INSTALLES, "disponibles": DISPONIBLES, "charge": True}

    def faux(*args, timeout=300):
        vu["appels"].append((args, timeout))
        sortie = ""
        if args[:2] == ("runtime", "ls"):
            sortie = vu["installes"]
        elif args[:3] == ("runtime", "get", "--list"):
            sortie = vu["disponibles"]
        elif args == ("ps",) and vu["charge"]:
            sortie = agent.CONFIG["modele"]
        return SimpleNamespace(returncode=0, stdout=sortie, stderr="")
    monkeypatch.setattr(agent, "_lms", faux)
    monkeypatch.setattr(agent, "say", vu["messages"].append)
    monkeypatch.setitem(agent.CONFIG, "gpu", "auto")
    monkeypatch.setattr(agent, "type_gpu", lambda: "nvidia")
    return vu


def commandes(vu):
    return [a for a, _ in vu["appels"] if a[:2] != ("runtime", "ls") and a[:3] != ("runtime", "get", "--list")]


def test_nvidia_cuda_le_plus_recent_puis_modele_recharge(lms):
    assert agent.choisir_moteur() is True
    meilleur = "llama.cpp-win-x86_64-nvidia-cuda13-avx2@1.30.0"         # CUDA 13 avant CUDA 12, même plus ancien
    assert commandes(lms) == [("runtime", "select", meilleur), ("ps",), ("unload", agent.CONFIG["modele"])]
    assert lms["messages"] == [f"🎮 Moteur cuda → sélection de {meilleur}"]


def test_cuda_recent_manquant_telecharge(lms):
    lms["installes"] = INSTALLES.replace("  llama.cpp-win-x86_64-nvidia-cuda13-avx2@1.30.0\n", "")
    lms["charge"] = False
    assert agent.choisir_moteur("cuda") is True
    cible = "llama.cpp-win-x86_64-nvidia-cuda13-avx2"
    assert (("runtime", "get", cible, "-y"), 1800) in lms["appels"]
    assert lms["messages"][0] == f"   Téléchargement du moteur {cible} (CUDA 13)..."
    assert ("unload", agent.CONFIG["modele"]) not in commandes(lms)                   # modèle pas chargé


def test_moteur_deja_selectionne_rien_ne_change(lms):
    lms["installes"] = INSTALLES.replace("vulkan-avx2@1.52.0", "vulkan-avx2@1.52.0   ✓")
    assert agent.choisir_moteur("vulkan") is True
    assert commandes(lms) == []
    assert lms["messages"] == ["🎮 Moteur vulkan → llama.cpp-win-x86_64-vulkan-avx2@1.52.0 (déjà sélectionné)"]


@pytest.mark.parametrize("reglage, demande, attendu", [
    ("amd", "cuda", "llama.cpp-win-x86_64-vulkan-avx2@1.52.0"),      # le réglage impose la famille de la carte
    ("amd", "cpu", "llama.cpp-win-x86_64-avx2@1.52.0"),              # le processeur reste le processeur
    ("cpu", "vulkan", "llama.cpp-win-x86_64-vulkan-avx2@1.52.0"),    # « cpu » n'impose rien aux cartes
    ("auto", None, "llama.cpp-win-x86_64-nvidia-cuda13-avx2@1.30.0"),  # auto : d'après la carte de ce PC
    ("intel", None, "llama.cpp-win-x86_64-vulkan-avx2@1.52.0"),
])
def test_reglage_gpu_et_famille_demandee(lms, monkeypatch, reglage, demande, attendu):
    monkeypatch.setitem(agent.CONFIG, "gpu", reglage)
    lms["charge"] = False
    assert agent.choisir_moteur(demande) is True
    assert commandes(lms) == [("runtime", "select", attendu), ("ps",)]


def test_sans_carte_graphique_moteur_processeur(lms, monkeypatch):
    monkeypatch.setattr(agent, "type_gpu", lambda: "cpu")
    lms["charge"] = False
    assert agent.choisir_moteur() is True
    assert commandes(lms) == [("runtime", "select", "llama.cpp-win-x86_64-avx2@1.52.0"), ("ps",)]


def test_aucun_moteur_de_la_famille(lms):
    lms["installes"] = "  llama.cpp-win-x86_64-avx2@1.52.0\n"
    assert agent.choisir_moteur("vulkan") is False
    assert commandes(lms) == []
    assert lms["messages"] == ["   ⚠️ Aucun moteur vulkan installé dans LM Studio (installe-le dans LM Studio → Runtime)"]
