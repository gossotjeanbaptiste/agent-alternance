"""Mode « Chrome à part » du formulaire La Bonne Alternance prérempli (et du formulaire du site d'une entreprise,
toujours par ce mode : l'extension n'agit sur un autre site qu'au clic sur son icône) : une fenêtre Chrome pilotée par LMAgent
(profil à part) ouvre la fiche, puis exécute web/extension/remplir.js, le même code de remplissage que l'extension.
Ce code ne clique JAMAIS sur « J'envoie ma candidature » : l'utilisateur relit et envoie lui-même."""
import sys
from pathlib import Path

RACINE = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parents[3]))
REMPLIR = RACINE / "web" / "extension" / "remplir.js"
REMPLIR_SITE = RACINE / "web" / "extension" / "remplir_site.js"   # formulaire du site d'une entreprise
RAISONS = {"sans_contact": "La Bonne Alternance n'a plus de contact pour cette entreprise : pas de formulaire. "
                           "La page est ouverte dans Chrome (téléphone ou site éventuels).",
           "sans_bouton": "Bouton « Candidature simplifiée » introuvable : la page est ouverte dans Chrome, "
                          "remplis-la à la main.",
           "sans_formulaire": "Le formulaire ne s'est pas ouvert : la page est dans Chrome, remplis-la à la main."}

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par formulaire_lba_chrome.nom
from ._remplir import _remplir  # noqa: E402,F401
from .ouvrir_et_remplir import ouvrir_et_remplir  # noqa: E402,F401
