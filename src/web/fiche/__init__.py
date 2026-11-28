"""Fiche d'une entreprise de la page Suivi (bouton ✏️) : nom, poste, adresse, contacts, lien, source, notes
modifiables. Une ou plusieurs adresses mail (colonne Email, séparées par « ; ») : toutes servent au suivi des
réponses et reçoivent les relances."""


CHAMPS = ["Entreprise", "Poste", "Lieu", "Contact", "Email", "Téléphone", "Lien", "Source", "Notes"]

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par fiche.nom
from .modifier import modifier  # noqa: E402,F401
