import commun
import messagerie


class MessagerieSurveillee:
    """La messagerie d'une routine (même interface que celle d'ouvrir()) : si l'Outlook classique plante ou se ferme,
    ou si la connexion IMAP (Gmail…) coupe, la routine se met en pause, rouvre la messagerie et reprend l'opération
    en cours ; sans retour après messagerie.ESSAIS_REPRISE essais, arrêt avec un message qui dit quoi faire
    (code de sortie avancement.CODE_MESSAGERIE). Une erreur alors que la messagerie répond reste une erreur normale."""

    def __init__(self, ouvrir):
        self._ouvrir = ouvrir
        self._ol = ouvrir()

    def __getattr__(self, nom):
        if nom.startswith("_"):     # pas de proxy pour nos propres attributs (évite une boucle sans fin)
            raise AttributeError(nom)
        valeur = getattr(self._ol, nom)
        return (lambda *a, **k: self._appeler(nom, a, k)) if callable(valeur) else valeur

    def _appeler(self, nom, a, k):
        eid = self._identifiant(k.get("base"))
        for reprise in range(3):    # une messagerie qui retombe aussitôt trois fois de suite : arrêt
            if reprise and self._deja_fait(nom, a):
                return 0 if nom == "readresser_brouillons" else None
            if reprise and eid:     # mail d'origine d'une relance : l'ancien objet est mort avec l'ancien Outlook
                k = dict(k, base=self._retrouver(eid))
            try:
                return getattr(self._ol, nom)(*a, **k)
            except BaseException as e:
                if not self._passagere(e) or self._repond():
                    raise
                derniere = e
                self._attendre_retour(e)
        self._arreter(derniere)

    @staticmethod
    def _passagere(e):
        return isinstance(e, Exception) or getattr(e, "passager", False)

    def _repond(self):
        try:
            return bool(self._ol.en_vie())
        except Exception:
            return False

    def _attendre_retour(self, erreur):
        if commun.GARDE:    # la pause a sa propre limite : le garde-fou couperait sans dire pourquoi
            commun.GARDE.cancel()
        nom, n = messagerie.nom_messagerie(), messagerie.ESSAIS_REPRISE
        commun.say(f"   ⏸️ {nom} ne répond plus ({erreur}) : routine en pause le temps qu'elle revienne "
                   f"({n} essais, un toutes les {messagerie.PAUSE_REPRISE_S} s)...")
        for essai in range(1, n + 1):
            commun.etape(f"⏸️ En pause : {nom} ne répond plus", f"nouvel essai {essai}/{n}")
            messagerie.time.sleep(messagerie.PAUSE_REPRISE_S)
            try:
                self._ol = self._ouvrir()
                if self._repond():
                    commun.say(f"   ▶️ {nom} répond de nouveau : la routine reprend")
                    return
            except BaseException as e:
                if isinstance(e, KeyboardInterrupt):
                    raise
                erreur = e
                if not self._passagere(e):   # connexion refusée (mot de passe) : attendre n'y changera rien
                    break
        self._arreter(erreur)

    def _arreter(self, erreur):
        import avancement
        cause = messagerie.cause_du_probleme(erreur)
        commun.etape("❌ Problème de messagerie détecté", cause)
        commun.say(f"❌ Problème de messagerie détecté : la routine s'arrête.\n   {cause}")
        raise SystemExit(avancement.CODE_MESSAGERIE)

    def _deja_fait(self, nom, a):
        """Après une reprise : brouillon déjà déposé juste avant la coupure ? (le refaire le mettrait en double)"""
        i = {"brouillon": 0, "readresser_brouillons": 1}.get(nom)
        if i is None or len(a) <= i:
            return False
        try:
            deja = self._ol.destinataires_brouillons()
        except Exception:
            return False
        return any(x in deja for x in messagerie.adresses(str(a[i] or "")))

    @staticmethod
    def _identifiant(base):
        try:
            return base.EntryID if base is not None else None    # Outlook ; un mail IMAP n'en a pas
        except Exception:
            return None

    def _retrouver(self, eid):
        try:
            return self._ol.ns.GetItemFromID(eid)
        except Exception:
            return None     # introuvable : relance en nouveau mail
