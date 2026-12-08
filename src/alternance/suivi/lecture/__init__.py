"""mettre_a_jour : lit la messagerie, passe chaque candidature suivie en revue (envois, non-remises, réponses,
relances dues), affiche le bilan puis écrit les brouillons de relance dus et réadresse les brouillons « adresse à
trouver » dont l'adresse a été trouvée depuis."""
from commun import CFG  # noqa: F401  (lu par les fonctions du paquet)
from commun import say  # noqa: F401  (lu par les fonctions du paquet)
from jours import date_relance  # noqa: F401  (lu par les fonctions du paquet)
from jours import prochain_ouvrable  # noqa: F401  (lu par les fonctions du paquet)
from mails import adresses  # noqa: F401  (lu par les fonctions du paquet)
from mails import domaine  # noqa: F401  (lu par les fonctions du paquet)
from mails import etiquette_a_trouver  # noqa: F401  (lu par les fonctions du paquet)
from messagerie import nom_messagerie  # noqa: F401  (lu par les fonctions du paquet)
from rapprochement import mots_distinctifs  # noqa: F401  (lu par les fonctions du paquet)
from tableau import HORS_MAIL  # noqa: F401  (lu par les fonctions du paquet)
from tableau import MAIL
from tableau import TRANSMISE
from tableau import as_date  # noqa: F401  (lu par les fonctions du paquet)
from suivi import ailleurs  # noqa: F401  (lu par les fonctions du paquet)
from suivi import envois  # noqa: F401  (lu par les fonctions du paquet)
from suivi import reponses  # noqa: F401  (lu par les fonctions du paquet)
from suivi.classement import reconnus_par_le_contenu  # noqa: F401  (lu par les fonctions du paquet)
from suivi.relance import preparer_relance  # noqa: F401  (lu par les fonctions du paquet)


# « Candidature transmise » reste suivie (la réponse des RH sera classée) mais n'est plus relancée
STATUTS_ACTIFS = {"Brouillon", MAIL, "Relance en brouillon", "Relance programmée", "Relancé", TRANSMISE}
NON_REMIS = (r"non remis|undeliverable|delivery has failed|échec de la remise|"
             r"n'a pas pu être remis|could not be delivered")
# avis d'un transfert automatique raté CHEZ le destinataire (sa boîte a reçu le mail, puis sa règle de transfert a
# échoué, ex. limite d'envoi de leur Microsoft 365) : l'adresse marche, ce n'est ni une non-remise ni une réponse
TRANSFERT_RATE = (r"5\.7\.236|pas pu transf[ée]rer votre courrier|couldn.t forward your message|"
                  r"unable to forward|exceeded its daily limit for sending")

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par suivi.lecture.nom
from .mes_adresses import mes_adresses  # noqa: E402,F401
from .passage import Passage  # noqa: E402,F401
from .ligne import Ligne  # noqa: E402,F401
from ._relance_due import _relance_due  # noqa: E402,F401
from ._passer_en_revue import _passer_en_revue  # noqa: E402,F401
from .transfert_rate import transfert_rate  # noqa: E402,F401
from .mettre_a_jour import mettre_a_jour  # noqa: E402,F401
from .etiqueter import etiqueter  # noqa: E402,F401
from .readresser_brouillons import readresser_brouillons  # noqa: E402,F401
