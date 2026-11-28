"""Retrouver une entreprise sur La Bonne Alternance (candidature d'une autre source, ex. ta liste perso) : par son
SIRET, sinon par son nom, parmi les recruteurs autour de son adresse (coordonnées par la Base Adresse Nationale).
Gardée seulement si La Bonne Alternance lui transmet les candidatures (recipient_id) : sinon sa page n'est qu'une fiche."""
from commun import CFG  # noqa: F401  (lu par les fonctions du paquet)
from tableau import norm  # noqa: F401  (lu par les fonctions du paquet)


API_ADRESSE = "https://api-adresse.data.gouv.fr/search/"
API_LBA = "https://api.apprentissage.beta.gouv.fr/api/job/v1/search"
RAYON_KM = 1          # l'entreprise est à son adresse : un petit rayon suffit et garde la recherche rapide

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par lba_recherche.nom
from .siret_de import siret_de  # noqa: E402,F401
from .coordonnees import coordonnees  # noqa: E402,F401
from ._recruteurs import _recruteurs  # noqa: E402,F401
from ._meme_entreprise import _meme_entreprise  # noqa: E402,F401
from .trouver import trouver  # noqa: E402,F401
