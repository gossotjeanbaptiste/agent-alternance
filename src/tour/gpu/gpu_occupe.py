import tour
from tour import gpu


def gpu_occupe(log=gpu._print):
    """Vrai si la carte graphique de la tour sert déjà à autre chose (un jeu, par exemple) :
    pas assez de mémoire libre pour le modèle, ou carte déjà très sollicitée.
    Dans ce cas on laisse la tour tranquille et le travail se fait sur ce PC."""
    if not gpu.T.get("verifier_gpu", True) or tour.modele_charge():
        return False  # vérification désactivée, ou modèle déjà en place : rien de plus à réserver
    g = tour.lire_gpu()
    if g is None:
        log("   ℹ️ Impossible de lire l'état de la carte graphique de la tour : on l'utilise quand même")
        return False
    raisons = []
    if g["libre_mo"] < gpu.T["vram_libre_min_mo"]:
        raisons.append(f"{g['libre_mo']} Mo libres sur {g['total_mo']} (il en faut {gpu.T['vram_libre_min_mo']})")
    if g["utilisation"] > gpu.T["gpu_utilisation_max"]:
        raisons.append(f"utilisée à {g['utilisation']} %")
    if raisons:
        log(f"   🎮 Carte graphique de la tour occupée ({', '.join(raisons)}) : un jeu tourne sans doute,"
            " on n'y touche pas et le travail se fait sur ce PC")
        return True
    return False
