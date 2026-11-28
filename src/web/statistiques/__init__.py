"""Chiffres du tableau de bord : indicateurs, candidatures envoyées par semaine (numéro de semaine ISO),
candidatures regroupées par étape et envois par canal."""
from suivi_donnees import EN_ATTENTE
from suivi_donnees import REPONDU  # noqa: F401  (lu par les fonctions du paquet)
from tableau import PAGE_A_POSTULER


SEMAINES = 16          # semaines affichées dans le graphique
ENTRETIENS = {"Entretien", "Demande de disponibilités", "Accepté", "Réponse positive"}
# étapes du graphique « Où en sont tes candidatures » : (nom, statuts) ; ce qui n'est nulle part va dans la dernière
ETAPES = [
    ("À postuler", set(PAGE_A_POSTULER)),
    ("En attente de réponse", EN_ATTENTE),
    ("Entretiens et réponses positives", ENTRETIENS),
    ("Autres réponses", {"Réponse à lire", "Candidature transmise"}),
    ("Refus", {"Refus"}),
    ("Sans suite", set()),       # sans réponse, abandonnées, adresses invalides…
]

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par statistiques.nom
from .a_repondu import a_repondu  # noqa: E402,F401
from .canal import canal  # noqa: E402,F401
from .libelle_semaine import libelle_semaine  # noqa: E402,F401
from .par_semaine import par_semaine  # noqa: E402,F401
from .etapes import etapes  # noqa: E402,F401
from .calculer import calculer  # noqa: E402,F401
