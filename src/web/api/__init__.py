"""Les actions de l'interface (appelées par le JavaScript des pages)."""
import threading  # noqa: F401  (lu par les fonctions du paquet)
from flask import Blueprint
from tableau import STATUTS  # noqa: F401  (lu par les fonctions du paquet)


api = Blueprint("api", __name__, url_prefix="/api")

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par api.nom
from .connexion import connexion  # noqa: E402,F401
from .assistant import assistant  # noqa: E402,F401
from .assistant_cv import assistant_cv  # noqa: E402,F401
from .deconnexion import deconnexion  # noqa: E402,F401
from .mot_de_passe import mot_de_passe  # noqa: E402,F401
from .statut import statut  # noqa: E402,F401
from .ajouter_au_suivi import ajouter_au_suivi  # noqa: E402,F401
from .importer_suivi import importer_suivi  # noqa: E402,F401
from .fiche_entreprise import fiche_entreprise  # noqa: E402,F401
from .ecrire import ecrire  # noqa: E402,F401
from .regenerer import regenerer  # noqa: E402,F401
from .vers_lba import vers_lba  # noqa: E402,F401
from .cartes_postuler import cartes_postuler  # noqa: E402,F401
from .exporter_a_trouver import exporter_a_trouver  # noqa: E402,F401
from .importer_adresses import importer_adresses  # noqa: E402,F401
from .formulaire import formulaire  # noqa: E402,F401
from .extension_installer import extension_installer  # noqa: E402,F401
from .extension_presente import extension_presente  # noqa: E402,F401
from .extension_fiche import extension_fiche  # noqa: E402,F401
from .extension_site import extension_site  # noqa: E402,F401
from .extension import extension  # noqa: E402,F401
from .ecartee import ecartee  # noqa: E402,F401
from .signature import signature  # noqa: E402,F401
from .profil import profil  # noqa: E402,F401
from .interdits import interdits  # noqa: E402,F401
from .enregistrer_reglages import enregistrer_reglages  # noqa: E402,F401
from .mise_a_jour_maintenant import mise_a_jour_maintenant  # noqa: E402,F401
from .etat_mise_a_jour import etat_mise_a_jour  # noqa: E402,F401
from .quitter import quitter  # noqa: E402,F401
from .arret import arret  # noqa: E402,F401
from .veille_proposee import veille_proposee  # noqa: E402,F401
from .maj_tour_en_attente import maj_tour_en_attente  # noqa: E402,F401
from .annuler_routine import annuler_routine  # noqa: E402,F401
from .lancer_routine import lancer_routine  # noqa: E402,F401
from .retirer_de_la_file import retirer_de_la_file  # noqa: E402,F401
from .liste_planification import liste_planification  # noqa: E402,F401
from .planifier import planifier  # noqa: E402,F401
from .etat_routine import etat_routine  # noqa: E402,F401
from .resume_routine import resume_routine  # noqa: E402,F401
from .historique import historique  # noqa: E402,F401
from .etat_tour import etat_tour  # noqa: E402,F401
from .action_tour import action_tour  # noqa: E402,F401
