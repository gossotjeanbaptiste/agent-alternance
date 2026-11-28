"""Liste des entreprises écartées par le filtre d'activité (codes NAF) de La Bonne Alternance.

Tenue à jour à chaque passage de la recherche dans donnees/entreprises_refusees.csv (non versionné ; s'ouvre
dans Excel) : une ligne par entreprise (SIRET), avec son activité, la raison de l'écart, la première et la dernière
fois qu'elle a été écartée, le nombre de passages et la décision prise dans l'interface (page « Écartées ») :
vide (à examiner), « Abandonnée » ou « Candidature demandée le JJ/MM/AAAA ».
"""
import donnees


FICHIER = donnees.chemin("entreprises_refusees.csv")
COLS = ["Entreprise", "SIRET", "Code NAF", "Activité", "Adresse", "Site", "Recherche", "Raison",
        "Première fois", "Dernière fois", "Passages", "Décision"]
ABANDONNEE = "Abandonnée"
DEMANDEE = "Candidature demandée"
FAITE = "Candidature faite"     # la candidature demandée a été écrite (entreprise présente dans le suivi)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par refus.nom
from .cle import cle  # noqa: E402,F401
from .raison import raison  # noqa: E402,F401
from .lire import lire  # noqa: E402,F401
from .ecrire import ecrire  # noqa: E402,F401
from .noter import noter  # noqa: E402,F401
from .decider import decider  # noqa: E402,F401
