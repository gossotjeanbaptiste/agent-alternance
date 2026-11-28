from flask import session
import auth


def connecte():
    """Vrai si la session correspond au compte actuel (un compte recréé invalide les anciennes sessions)."""
    ident = session.get("connecte")
    return bool(ident) and auth.compte_existe() and ident == auth.identifiant()
