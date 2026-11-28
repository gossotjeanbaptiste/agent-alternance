import imap


class Imap(imap.Connexion, imap.Lecture, imap.Brouillons, imap.Etiquettes):
    """Même interface que outlook.Outlook (envois, recus, brouillon…)."""
    # Mails programmés (« Programmer l'envoi ») : Gmail les retrouve avec la recherche « in:scheduled ».
    # Une autre messagerie IMAP ne les montre pas : un brouillon de relance disparu sans envoi est
    # alors supposé programmé plutôt que supprimé (voir suivi/).
    voit_programmes = False  # passe à True si la recherche Gmail marche (voir programmes())
