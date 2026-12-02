"""Où trouver de nouvelles entreprises : feuille « À contacter », alertes LinkedIn, La Bonne Alternance."""
import urllib.request  # noqa: F401  (lu par les fonctions du paquet)
import boucle  # noqa: F401  (lu par les fonctions du paquet)
import reglages
from commun import CFG  # noqa: F401  (lu par les fonctions du paquet)
from commun import say  # noqa: F401  (lu par les fonctions du paquet)
from modele import llm_json  # noqa: F401  (lu par les fonctions du paquet)


# Activités (codes NAF) acceptées pour les candidatures spontanées : logiciel ou matériel informatique.
# Un préfixe suffit : "62" couvre 62.01Z, 62.02A… Modifiable dans config_alternance.json (« naf_acceptes »).
NAF_ACCEPTES = reglages.NAF_ACCEPTES   # modifiable dans la page Paramètres (section « La Bonne Alternance »)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par sources.nom
from .depuis_a_contacter import depuis_a_contacter  # noqa: E402,F401
from .depuis_linkedin import depuis_linkedin  # noqa: E402,F401
from ._sans_accents import _sans_accents  # noqa: E402,F401
from ._distance_km import _distance_km  # noqa: E402,F401
from .poids_villes import poids_villes  # noqa: E402,F401
from .ordre_pondere import ordre_pondere  # noqa: E402,F401
from .activite_acceptee import activite_acceptee  # noqa: E402,F401
from ._interroger_lba import _interroger_lba  # noqa: E402,F401
from ._fiche_ecartee import _fiche_ecartee  # noqa: E402,F401
from ._fiche_retenue import _fiche_retenue  # noqa: E402,F401
from ._trier_entreprises import _trier_entreprises  # noqa: E402,F401
from .depuis_lba import depuis_lba  # noqa: E402,F401
