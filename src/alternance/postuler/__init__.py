"""Assistant pour postuler par formulaire (La Bonne Alternance, site de l'entreprise), entreprise par entreprise.

    python src\\alternance\\postuler
    python src\\alternance\\postuler --reponses   (écrit seulement les réponses manquantes, sans rien ouvrir)

Pour chaque ligne « À postuler » du tableau (La Bonne Alternance ou formulaire du site de l'entreprise) :
  1. ouvre la page de l'entreprise (La Bonne Alternance, ou le formulaire de contact) dans ton navigateur ;
  2. copie la lettre (avec ta signature) dans le presse-papiers : il n'y a plus qu'à coller (Ctrl+V) ;
     les réponses aux trois questions du formulaire (motivations, missions, expériences)
     se copient avec les touches 1, 2 et 3 ;
  3. te demande ce que tu as fait, et met le tableau à jour.

La lettre vient de recherche.py (gardée dans alternance/donnees/reponses_lba.json, ou dans un ancien
brouillon « [À postuler…] » de la messagerie). S'il n'y en a pas, elle est écrite par le modèle. C'est toujours toi qui envoies le formulaire.
Ferme le tableau Excel avant de lancer.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # modules de la routine (src/alternance)
import commun  # noqa: E402
from commun import CFG, P  # noqa: E402
import reponses  # noqa: E402
from tableau import A_POSTULER, C_FORMULAIRE, C_LBA, LBA, Suivi  # noqa: E402


SANS_DESTINATAIRE = "#sans_destinataire"   # clé de lettres_des_brouillons : [(objet, lettre)] des brouillons sans adresse

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par postuler.nom
from .copier import copier  # noqa: E402,F401
from .signature import signature  # noqa: E402,F401
from .nettoyer import nettoyer  # noqa: E402,F401
from .lettres_des_brouillons import lettres_des_brouillons  # noqa: E402,F401
from .ecrire_lettre import ecrire_lettre  # noqa: E402,F401
from .preparer_modele import preparer_modele  # noqa: E402,F401
from .reponses_de import reponses_de  # noqa: E402,F401
from .questions import questions  # noqa: E402,F401
from .ecrire_reponses_manquantes import ecrire_reponses_manquantes  # noqa: E402,F401
from ._preparer import _preparer  # noqa: E402,F401
from ._reponses_pretes import _reponses_pretes  # noqa: E402,F401
from ._choix import _choix  # noqa: E402,F401
from ._proposer import _proposer  # noqa: E402,F401
from ._noter_choix import _noter_choix  # noqa: E402,F401
from .main import main  # noqa: E402,F401
