"""Lecture d'un mail reçu au sujet d'une candidature faite en dehors de LM Agent : de quelle entreprise il parle,
pour quel poste, et ce qu'il dit (accusé de réception, refus, entretien…).

Formats connus lus directement (sans le modèle) : HelloWork, Indeed, LinkedIn, La Bonne Alternance.
Les autres (logiciel de recrutement d'une entreprise, cabinet…) sont confiés au modèle, seulement si le sujet
parle d'une candidature.
"""
import re
from mails import domaine  # noqa: F401  (lu par les fonctions du paquet)
from suivi import classement  # noqa: F401  (lu par les fonctions du paquet)


SUJET_CANDIDATURE = re.compile(r"candidat|postul|application|applied", re.I)
# mails de plateformes qui parlent de candidature sans en être une (relance pour postuler, offres, alertes)
PAS_UNE_CANDIDATURE = re.compile(r"finalis|déposez votre candidature|recrute au poste|offres? d.emploi|"
                                 r"nouvelles offres|alerte|votre compte", re.I)
# expéditeurs lus seulement par leurs formats connus (le reste : publicité, réseau, alertes)
PLATEFORMES = {"emails.hellowork.com": "HelloWork", "hellowork.com": "HelloWork", "indeed.com": "Indeed",
               "linkedin.com": "LinkedIn", "apprentissage.beta.gouv.fr": "La Bonne Alternance"}


SUJETS_LBA = re.compile(r"(Votre candidature chez|Votre candidature n'a pas pu être envoyée à|Suite donnée à votre "
                        r"candidature -|R[ée]ponse n[ée]gative de .+? à la candidature de) .+", re.I)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par suivi.ailleurs_lecture.nom
from .lu import Lu  # noqa: E402,F401
from .modele_injoignable import ModeleInjoignable  # noqa: E402,F401
from .nomme_l_entreprise import nomme_l_entreprise  # noqa: E402,F401
from ._plateforme import _plateforme  # noqa: E402,F401
from ._propre import _propre  # noqa: E402,F401
from ._texte import _texte  # noqa: E402,F401
from ._lire_la_bonne_alternance import _lire_la_bonne_alternance  # noqa: E402,F401
from .lire_format_connu import lire_format_connu  # noqa: E402,F401
from ._classee import _classee  # noqa: E402,F401
from .lire_avec_le_modele import lire_avec_le_modele  # noqa: E402,F401
