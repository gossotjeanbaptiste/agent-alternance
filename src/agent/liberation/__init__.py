"""À la fin (appelé automatiquement) : modèle déchargé et LM Studio refermé, seulement si c'est le script qui les a
chargés ou ouverts. Dans une boucle de passages, seul le dernier referme (voir src/boucle/) : les autres transmettent
ce qui reste ouvert au passage suivant."""

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par agent.liberation.nom
from ._reprendre_boucle import _reprendre_boucle  # noqa: E402,F401
from ._garder_pour_le_passage_suivant import _garder_pour_le_passage_suivant  # noqa: E402,F401
from .liberer_modele import liberer_modele  # noqa: E402,F401
