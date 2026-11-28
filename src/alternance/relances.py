"""Uniquement le suivi : lit Outlook, met à jour le tableau (envois, réponses, adresses invalides)
et prépare les relances dues en brouillon. Ne cherche pas de nouvelles entreprises.

    python src\\alternance\\relances.py            (ajoute --essai pour ne rien écrire)
    .\\outils\\planifier.ps1 (ou page Routines de l'interface) -Tache relances -Heure 10:00
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))


def relances():
    """Lance la routine « relances » (alternance.main)."""
    import alternance
    alternance.main("relances")


# seulement quand le fichier est exécuté : importé (tests, outils), il ne lance rien
if __name__ == "__main__":
    relances()
