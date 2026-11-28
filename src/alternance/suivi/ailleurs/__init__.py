"""Candidatures faites en dehors de LM Agent (Indeed, HelloWork, LinkedIn, La Bonne Alternance, site d'une
entreprise…) : leurs accusés de réception et réponses, reçus par mail, complètent le tableau.

Après la revue des candidatures du tableau, chaque mail reçu qu'aucune ligne n'a rattaché et qui parle d'une
candidature est lu (ailleurs_lecture.py), puis :
- entreprise déjà dans le tableau : « À postuler » -> « Candidaté (…) » à la date du mail, réponse classée ;
- sinon nouvelle ligne, si le poste est de l'informatique (pas « Serveur H/F » d'une candidature à côté).
Les mails lus sont notés dans donnees/mails_candidatures.json : ils ne sont pas relus (ni rajoutés si tu
supprimes la ligne). Un mail que le modèle n'a pas pu lire est relu au passage suivant.
"""
from commun import CFG  # noqa: F401  (lu par les fonctions du paquet)
from commun import say  # noqa: F401  (lu par les fonctions du paquet)
from mails import DOMAINES_PERSO  # noqa: F401  (lu par les fonctions du paquet)
from mails import domaine  # noqa: F401  (lu par les fonctions du paquet)
from mails import adresses as adresses_cellule  # noqa: F401  (lu par les fonctions du paquet)
from tableau import A_POSTULER  # noqa: F401  (lu par les fonctions du paquet)
from tableau import C_AUTRE  # noqa: F401  (lu par les fonctions du paquet)
from tableau import C_FORMULAIRE
from tableau import C_LBA
from tableau import C_LINKEDIN
from tableau import FORMULAIRE  # noqa: F401  (lu par les fonctions du paquet)
from tableau import LBA  # noqa: F401  (lu par les fonctions du paquet)
from tableau import as_date  # noqa: F401  (lu par les fonctions du paquet)
from tableau import norm  # noqa: F401  (lu par les fonctions du paquet)
from suivi.ailleurs_lecture import ModeleInjoignable  # noqa: F401  (lu par les fonctions du paquet)
from suivi.ailleurs_lecture import lire_avec_le_modele  # noqa: F401  (lu par les fonctions du paquet)
from suivi.ailleurs_lecture import lire_format_connu  # noqa: F401  (lu par les fonctions du paquet)
from suivi.reponses import STATUT_DU_TYPE  # noqa: F401  (lu par les fonctions du paquet)


FICHIER = "mails_candidatures.json"
GARDES = 3000          # mails lus dont on garde la trace
MAX_MODELE = 40        # mails confiés au modèle par passage (les suivants au passage d'après)
FINAUX = {"Accepté", "Abandonné"}
CANAL = {"La Bonne Alternance": C_LBA, "LinkedIn": C_LINKEDIN, "Site de l'entreprise": C_FORMULAIRE}

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par suivi.ailleurs.nom
from ._cle import _cle  # noqa: E402,F401
from ._deja_lus import _deja_lus  # noqa: E402,F401
from ._noter_lus import _noter_lus  # noqa: E402,F401
from ._sans_accents import _sans_accents  # noqa: E402,F401
from .informatique import informatique  # noqa: E402,F401
from ._meme_nom import _meme_nom  # noqa: E402,F401
from ._ligne import _ligne  # noqa: E402,F401
from ._date_traitee import _date_traitee  # noqa: E402,F401
from ._derniere_reponse import _derniere_reponse  # noqa: E402,F401
from ._canal import _canal  # noqa: E402,F401
from ._mettre_a_jour import _mettre_a_jour  # noqa: E402,F401
from ._ajouter import _ajouter  # noqa: E402,F401
from ._lire_un_mail import _lire_un_mail  # noqa: E402,F401
from ._deja_connus import _deja_connus  # noqa: E402,F401
from .traiter import traiter  # noqa: E402,F401
