"""Classement d'une réponse reçue par le modèle, et réponses reconnues par leur contenu (signature surtout)."""
from mails import DOMAINES_PERSO  # noqa: F401  (lu par les fonctions du paquet)
from mails import adresses  # noqa: F401  (lu par les fonctions du paquet)
from mails import domaine  # noqa: F401  (lu par les fonctions du paquet)
from mails import est_adresse  # noqa: F401  (lu par les fonctions du paquet)
from modele import llm_json  # noqa: F401  (lu par les fonctions du paquet)
from rapprochement import preuves_dans_le_mail  # noqa: F401  (lu par les fonctions du paquet)
from tableau import HORS_MAIL  # noqa: F401  (lu par les fonctions du paquet)

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par suivi.classement.nom
from .classer_reponse import classer_reponse  # noqa: E402,F401
from .reconnus_par_le_contenu import reconnus_par_le_contenu  # noqa: E402,F401
