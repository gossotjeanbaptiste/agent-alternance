"""Formulaire « Candidature simplifiée » de La Bonne Alternance prérempli (bouton « Ouvrir le formulaire prérempli »
de la page À postuler) : ce module prépare les données ; formulaire_lba_chrome.py les met dans le formulaire.
Identité (signature des formulaires), « Ma recherche d'alternance » (réglages de la section « Formulaire La Bonne
Alternance prérempli »), message (la lettre), réponses aux questions, CV. Rien n'est jamais envoyé par LMAgent."""


TAILLE_CV_MAX = 3 * 1024 * 1024        # limite du site
FORMATS_CV = (".pdf", ".docx", ".doc")
LIMITE_RECHERCHE = 200                 # « La taille des champs est limitée à 200 caractères »
# question du site -> clé des réponses de LMAgent (reglages.QUESTIONS), reconnue à des mots de son intitulé
MOTS_QUESTIONS = {"motivations": ("pourquoi", "rejoindre", "motivation"), "missions": ("mission",),
                  "experiences": ("expérience", "experience", "stage")}
SITUATIONS = {"déjà inscrit(e) en formation": 0, "pas encore inscrit(e) en formation": 1}

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par formulaire_lba.nom
from .nom_et_prenom import nom_et_prenom  # noqa: E402,F401
from ._cv_valide import _cv_valide  # noqa: E402,F401
from .choisir_cv import choisir_cv  # noqa: E402,F401
from .cv_du_formulaire import cv_du_formulaire  # noqa: E402,F401
from .cv_pour_le_navigateur import cv_pour_le_navigateur  # noqa: E402,F401
from .cle_question import cle_question  # noqa: E402,F401
from .cle_fiche import cle_fiche  # noqa: E402,F401
from .lien_connu import lien_connu  # noqa: E402,F401
from .reponses_presentes import reponses_presentes  # noqa: E402,F401
from .champs import champs  # noqa: E402,F401
