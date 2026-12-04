"""Candidatures par formulaire (La Bonne Alternance, site de l'entreprise) : lettre et réponses.

Pas de brouillon dans la messagerie pour ces candidatures : la lettre et les réponses aux
questions du formulaire La Bonne Alternance sont gardées dans alternance/donnees/reponses_lba.json
(données personnelles, non versionné), rangées par lien pour postuler.
"""
import donnees
import reglages
from commun import PROFIL  # noqa: F401  (lu par les fonctions du paquet)
from commun import interdits  # noqa: F401  (lu par les fonctions du paquet)
from commun import PROJETS_SANS_NOM  # noqa: F401  (lu par les fonctions du paquet)


FICHIER = donnees.chemin("reponses_lba.json")

# (clé, titre affiché, consigne pour le modèle) : modifiables dans la page Paramètres
QUESTIONS = [(cle, reglages.valeur(f"redaction.questions.{cle}.titre"),
              reglages.valeur(f"redaction.questions.{cle}.consigne")) for cle in reglages.QUESTIONS]

SPONTANEE = "Candidature spontanée"   # poste noté quand La Bonne Alternance n'a pas d'offre pour l'entreprise

# Le modèle inventait le secteur d'une entreprise d'après son nom (« Xxx Tech » -> « éditeur de logiciels de… ») :
# règle ajoutée à toutes les consignes de lettre et de réponses.
NE_PAS_INVENTER = (
    "RÈGLE ABSOLUE SUR L'ENTREPRISE : son secteur d'activité, ses produits, ses services, ses clients, ses projets ou "
    "ses technologies ne peuvent venir QUE de « Ce qu'on sait de l'entreprise » ci-dessus, recopiés sans rien ajouter. "
    "Ne déduis RIEN de son nom ni de sa ville, ne devine pas son métier. Si cette information manque (« rien de plus »), "
    "ne nomme aucun secteur, produit ou client : parle de l'entreprise en termes généraux (son équipe, l'intérêt du "
    "poste, ce que l'alternance m'apportera et ce que je peux apporter). Ne commente JAMAIS le nom de l'entreprise : "
    "ne dis pas qu'il m'inspire, m'évoque, m'attire, me parle ou reflète quelque chose.\n")

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par reponses.nom
from .infos_du_tableau import infos_du_tableau  # noqa: E402,F401
from .questions_attendues import questions_attendues  # noqa: E402,F401
from .manque import manque  # noqa: E402,F401
from .rediger_reponses import rediger_reponses  # noqa: E402,F401
from .lire import lire  # noqa: E402,F401
from .enregistrer import enregistrer  # noqa: E402,F401
from .enregistrer_lettre import enregistrer_lettre  # noqa: E402,F401
from .lettres import lettres  # noqa: E402,F401
from .a_des_reponses import a_des_reponses  # noqa: E402,F401
from .en_liste import en_liste  # noqa: E402,F401
