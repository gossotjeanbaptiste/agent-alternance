"""Classement d'une réponse reçue par le modèle, et réponses reconnues par leur contenu (signature surtout)."""
from mails import DOMAINES_PERSO  # noqa: F401  (lu par les fonctions du paquet)
from mails import adresses  # noqa: F401  (lu par les fonctions du paquet)
from mails import domaine  # noqa: F401  (lu par les fonctions du paquet)
from mails import est_adresse  # noqa: F401  (lu par les fonctions du paquet)
from modele import llm_json  # noqa: F401  (lu par les fonctions du paquet)
from rapprochement import preuves_dans_le_mail  # noqa: F401  (lu par les fonctions du paquet)
from tableau import HORS_MAIL  # noqa: F401  (lu par les fonctions du paquet)

# sens des types de réponse, dans toutes les consignes de classement (classer_reponse, ailleurs_lecture) : un simple
# remerciement classé « positive » sortait la candidature du suivi (statut « Réponse positive », plus de relance)
SENS_TYPES = (
    '"automatique" = accusé de réception ou simple remerciement pour la candidature, sans décision ni suite '
    'concrète, même écrit par une personne ou un assistant IA. '
    '"positive" = l\'entreprise se dit intéressée ET propose une suite concrète (échange, rencontre, documents à '
    'envoyer) ; un remerciement ou un « nous étudions votre candidature » n\'est pas positif. '
    '"disponibilites" = on demande ses disponibilités ou de convenir d\'un créneau (appel, entretien) sans date '
    'fixée ; "entretien" = entretien avec une date fixée. '
    '"transmise" = la personne dit avoir transmis / transféré / fait suivre la candidature à un autre service, aux '
    'RH ou à un collègue, sans décision pour l\'instant. ')

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par suivi.classement.nom
from .classer_reponse import classer_reponse  # noqa: E402,F401
from .reconnus_par_le_contenu import reconnus_par_le_contenu  # noqa: E402,F401
