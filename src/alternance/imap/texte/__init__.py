"""Lecture d'un mail IMAP : dates, adresses, en-têtes encodés, texte et HTML du corps."""

MOIS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

# une fonction par fichier ; ré-exportées ici : appeler et remplacer (tests) par imap.texte.nom
from ._date_imap import _date_imap  # noqa: E402,F401
from ._date_locale import _date_locale  # noqa: E402,F401
from ._adresses import _adresses  # noqa: E402,F401
from ._decoder import _decoder  # noqa: E402,F401
from ._texte import _texte  # noqa: E402,F401
from ._texte_en_html import _texte_en_html  # noqa: E402,F401
