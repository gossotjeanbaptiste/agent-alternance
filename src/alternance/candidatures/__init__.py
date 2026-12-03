"""Choix des nouvelles entreprises et rédaction des candidatures en brouillon."""
import annuaire  # noqa: F401  (lu par les fonctions du paquet)
from commun import CFG  # noqa: F401  (lu par les fonctions du paquet)
from commun import PROFIL  # noqa: F401  (lu par les fonctions du paquet)
from commun import interdits  # noqa: F401  (lu par les fonctions du paquet)
from commun import say  # noqa: F401  (lu par les fonctions du paquet)
from mails import DOMAINES_PERSO  # noqa: F401  (lu par les fonctions du paquet)
from mails import adresses  # noqa: F401  (lu par les fonctions du paquet)
from mails import destinataire_a_trouver  # noqa: F401  (lu par les fonctions du paquet)
from mails import domaine  # noqa: F401  (lu par les fonctions du paquet)
from mails import est_generique  # noqa: F401  (lu par les fonctions du paquet)
from mails import texte_vers_html  # noqa: F401  (lu par les fonctions du paquet)
from modele import llm_json  # noqa: F401  (lu par les fonctions du paquet)
from sites import explorer_site  # noqa: F401  (lu par les fonctions du paquet)
from sites import trouver_site  # noqa: F401  (lu par les fonctions du paquet)
from sources import depuis_a_contacter  # noqa: F401  (lu par les fonctions du paquet)
from sources import depuis_lba  # noqa: F401  (lu par les fonctions du paquet)
from sources import depuis_linkedin  # noqa: F401  (lu par les fonctions du paquet)
from tableau import FORMULAIRE  # noqa: F401  (lu par les fonctions du paquet)
from tableau import LBA  # noqa: F401  (lu par les fonctions du paquet)
from tableau import deja_contactee  # noqa: F401  (lu par les fonctions du paquet)
from tableau import norm  # noqa: F401  (lu par les fonctions du paquet)
from tableau import retenir  # noqa: F401  (lu par les fonctions du paquet)
import sites_connus  # noqa: F401,E402  (sites déjà fouillés : lu par les fonctions du paquet)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par candidatures.nom
from .rediger_candidature import rediger_candidature  # noqa: E402,F401
from ._chercher_adresse import _chercher_adresse  # noqa: E402,F401
from ._examiner import _examiner  # noqa: E402,F401
from ._noter_retenue import _noter_retenue  # noqa: E402,F401
from ._choisir import _choisir  # noqa: E402,F401
from ._notes import _notes  # noqa: E402,F401
from ._statut import _statut  # noqa: E402,F401
from ._deposer import _deposer  # noqa: E402,F401
from ._reponses_formulaire import _reponses_formulaire  # noqa: E402,F401
from ._ajouter_au_tableau import _ajouter_au_tableau  # noqa: E402,F401
from ._ecrire_candidature import _ecrire_candidature  # noqa: E402,F401
from .nouvelles_candidatures import nouvelles_candidatures  # noqa: E402,F401
