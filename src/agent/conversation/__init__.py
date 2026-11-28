"""Conversation avec le modèle (outils compris) : chat interactif, tâche automatique, ligne de commande."""

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par agent.conversation.nom
from .chat import chat  # noqa: E402,F401
from ._executer import _executer  # noqa: E402,F401
from .run_turn import run_turn  # noqa: E402,F401
from .run_auto import run_auto  # noqa: E402,F401
from .run_chat import run_chat  # noqa: E402,F401
from .main import main  # noqa: E402,F401
