from datetime import datetime
from datetime import timedelta
import commun
import re
import reglages
import subprocess
import time
import outlook


class Outlook:
    voit_programmes = True  # Boîte d'envoi et brouillons planifiés visibles

    def __init__(self):
        import win32com.client
        # Lancé caché par COM, Outlook ne peut pas afficher sa fenêtre de connexion et reste bloqué.
        # On l'ouvre donc normalement (fenêtre visible) s'il ne tourne pas déjà.
        if not outlook._outlook_lance():
            exe = next((p for p in outlook._chemins_outlook() if p.exists()), None)
            if exe:
                outlook.say("   Ouverture de l'Outlook classique (connecte-toi si une fenêtre le demande)...")
                subprocess.Popen([str(exe)])
                time.sleep(int(reglages.valeur("outlook.attente_ouverture_s")))
        self.app = win32com.client.Dispatch("Outlook.Application")
        self.ns = self.app.GetNamespace("MAPI")
        self.inbox = self.ns.GetDefaultFolder(6)
        self.sent = self.ns.GetDefaultFolder(5)
        self._cache_recus = None
        self._utc = datetime.now().astimezone().utcoffset()  # Outlook donne les heures en UTC
        # Le nouvel Outlook ajoute déjà ta signature automatiquement à l'ouverture du brouillon :
        # dans ce cas laisser "ajouter_signature" à false, sinon elle apparaît deux fois.

    @staticmethod
    def _addr(entry_or_recipient):
        try:
            a = entry_or_recipient.Address or ""
            if "@" in a:
                return a.lower()
            ex = entry_or_recipient.AddressEntry.GetExchangeUser()
            if ex and "@" in (ex.PrimarySmtpAddress or ""):
                return ex.PrimarySmtpAddress.lower()
        except Exception:
            pass
        try:  # destinataire pas encore « résolu » (brouillon créé par script) : l'adresse est dans le nom
            n = (entry_or_recipient.Name or "").strip().strip("'\"<>")
            return n.lower() if "@" in n else ""
        except Exception:
            return ""

    def en_vie(self):
        """Outlook tourne et répond (sinon une routine se met en pause : messagerie.MessagerieSurveillee)."""
        try:
            return outlook._outlook_lance() and self.ns.GetDefaultFolder(6) is not None
        except Exception:
            return False

    def mes_adresses(self):
        """Adresses de tes comptes Outlook : un mail reçu qui vient de l'une d'elles n'est pas une réponse."""
        res = set()
        try:
            res |= {(c.SmtpAddress or "").lower() for c in self.ns.Accounts}
        except Exception:
            pass
        try:
            res.add(self._addr(self.ns.CurrentUser))
        except Exception:
            pass
        return {a for a in res if "@" in a}

    def _recent(self, folder, champ, jours, limite=1500):
        items = folder.Items
        items.Sort(f"[{champ}]", True)
        mini = datetime.now() - timedelta(days=jours)
        for n, it in enumerate(items):
            if n >= limite:
                break
            try:
                t = getattr(it, champ)
                t = datetime(t.year, t.month, t.day, t.hour, t.minute)
            except Exception:
                continue
            if t < mini:
                break
            yield it, t

    def envois(self, jours=120):
        """{adresse: [(date, sujet, item), ...]} des mails envoyés."""
        res = {}
        n = 0
        for it, t in self._recent(self.sent, "SentOn", jours):
            n += 1
            try:
                for r in it.Recipients:
                    res.setdefault(self._addr(r), []).append((t, it.Subject or "", it))
            except Exception:
                pass
        outlook.say(f"   {n} mails envoyés lus ({jours} derniers jours)")
        return res

    def recus(self, jours=120):
        """Mails reçus (avec les avis de non-remise). Lecture en bloc via la vue « Table »
        d'Outlook, bien plus rapide que d'ouvrir chaque mail ; résultat gardé en cache."""
        mini = datetime.now() - timedelta(days=jours)
        if self._cache_recus and self._cache_recus[0] <= mini:
            return [m for m in self._cache_recus[1] if m["date"] >= mini]
        out = []
        t = self.inbox.GetTable()
        t.Sort("[ReceivedTime]", True)
        cols = t.Columns
        cols.RemoveAll()
        for c in ("EntryID", "Subject", "ReceivedTime", "MessageClass", "SenderEmailAddress"):
            cols.Add(c)
        while not t.EndOfTable:
            eid, sujet, recu, cls, de = t.GetNextRow().GetValues()
            try:
                d = datetime(recu.year, recu.month, recu.day, recu.hour, recu.minute) + self._utc
            except Exception:
                continue
            if d < mini:
                break
            cls = cls or ""
            out.append(outlook.Msg(self.ns, id=eid, date=d, sujet=sujet or "", classe=cls,
                           de=(de or "").lower() if "REPORT" not in cls.upper() else ""))
        outlook.say(f"   {len(out)} mails reçus lus ({jours} derniers jours)")
        self._cache_recus = (mini, out)
        return out

    def _destinataires(self, num_dossier):
        res = {}
        try:
            for it in self.ns.GetDefaultFolder(num_dossier).Items:
                try:
                    quand = it.DeferredDeliveryTime
                    if quand.year > 4000:  # « pas de date » pour Outlook
                        quand = None
                    else:  # déjà en heure locale, mais étiquetée UTC par pywin32 (comme SentOn) : ne pas convertir
                        quand = datetime(quand.year, quand.month, quand.day, quand.hour, quand.minute)
                except Exception:
                    quand = None
                try:
                    for r in it.Recipients:
                        res[self._addr(r)] = quand
                except Exception:
                    pass
        except Exception:
            pass
        return res

    def destinataires_brouillons(self):
        """Adresses des destinataires des brouillons (dossier Brouillons)."""
        lus = self._brouillons_lus()
        if lus is None:     # liste rapide illisible : chaque brouillon ouvert, comme avant
            return set(self._destinataires(16))
        return {a for _, _, dest in lus for a in dest}

    def programmes(self):
        """{adresse: date d'envoi prévue} des mails que tu as planifiés, en attente de leur heure :
        - « Planifier l'envoi » du nouvel Outlook : le mail reste dans Brouillons, avec sa date d'envoi ;
        - envoi différé de l'Outlook classique : le mail attend dans la Boîte d'envoi."""
        res = {a: q for a, q in self._destinataires(16).items() if q}
        res.update(self._destinataires(4))
        return res

    def _table_brouillons(self):
        """[(identifiant, date de modification)] des brouillons, dans l'ordre du dossier, lus d'un coup (GetTable :
        ~0,2 s pour 80 brouillons au lieu de ~1 s en les ouvrant). Identifiant court, valable tant qu'Outlook tourne."""
        t = self.ns.GetDefaultFolder(16).GetTable()
        cols = t.Columns
        cols.RemoveAll()
        cols.Add("EntryID")
        cols.Add("LastModificationTime")
        lignes = []
        while not t.EndOfTable:
            lignes.append(tuple(t.GetNextRow().GetValues()))
        return lignes

    def _brouillons_lus(self):
        """[(sujet, texte, [destinataires])] des brouillons, ou None si la liste rapide est illisible. Seuls les
        brouillons nouveaux ou modifiés depuis la dernière lecture sont ouverts ; les autres viennent de
        outlook.BROUILLONS (identifiant -> (date de modification, textes)), d'où un brouillon supprimé sort."""
        try:
            lignes = self._table_brouillons()
        except Exception:
            return None
        cache, res = outlook.BROUILLONS, []
        for eid, quand in lignes:
            if eid not in cache or cache[eid][0] != quand:
                try:
                    it = self.ns.GetItemFromID(eid)
                    cache[eid] = (quand, (it.Subject or "", it.Body or "", [self._addr(r) for r in it.Recipients]))
                except Exception:   # illisible : sauté, comme avant
                    cache.pop(eid, None)
                    continue
            sujet, texte, dest = cache[eid][1]
            res.append((sujet, texte, list(dest)))
        for eid in set(cache) - {e for e, _ in lignes}:
            del cache[eid]
        return res

    def textes_brouillons(self):
        """[(sujet, texte, [destinataires])] des brouillons (pour la page « À postuler »)."""
        lus = self._brouillons_lus()
        if lus is not None:
            return lus
        res = []
        for it in self.ns.GetDefaultFolder(16).Items:
            try:
                res.append((it.Subject or "", it.Body or "", [self._addr(r) for r in it.Recipients]))
            except Exception:
                pass
        return res

    def supprimer_brouillons(self, adresse):
        """Met à la corbeille (Éléments supprimés) les brouillons adressés à cette adresse. Renvoie leur nombre."""
        cibles = set(outlook.adresses(adresse))          # une ou plusieurs adresses (« a@x.fr; b@x.fr »)
        if not cibles or commun.ESSAI:
            return 0
        a_supprimer = self._brouillons_vers(cibles)
        for it in a_supprimer:
            it.Delete()
        return len(a_supprimer)

    def _brouillons_vers(self, cibles):
        """Brouillons adressés à l'une des adresses cibles, listés d'abord (supprimer ou modifier en parcourant le
        dossier saute des mails)."""
        res = []
        for it in self.ns.GetDefaultFolder(16).Items:
            try:
                if cibles & {self._addr(r) for r in it.Recipients}:
                    res.append(it)
            except Exception:
                pass
        return res

    def readresser_brouillons(self, ancienne, nouvelle):
        """Brouillons adressés à ancienne (« … (adresse à trouver) ») réadressés à nouvelle (une ou plusieurs
        adresses), modifiés sur place (lettre et pièces jointes gardées) ; catégorie « Adresse à trouver » retirée.
        Renvoie leur nombre."""
        cibles, dest = set(outlook.adresses(ancienne)), outlook.adresses(nouvelle)
        if not cibles or not dest or commun.ESSAI:
            return 0
        a_faire = self._brouillons_vers(cibles)
        nom, sep = outlook.etiquette_a_trouver(), outlook._separateur_liste()
        for it in a_faire:
            it.To = "; ".join(dest)
            try:
                it.Recipients.ResolveAll()
            except Exception:
                pass
            nouvelles = outlook.categories_modifiees(it.Categories, nom, False, sep) if nom else None
            if nouvelles is not None:
                it.Categories = nouvelles
            it.Save()
        return len(a_faire)

    def brouillon(self, a, sujet, corps_html, pieces=(), envoi_differe=None, base=None):
        if commun.ESSAI:
            outlook.say(f"   [essai] brouillon -> {a or '(sans destinataire)'} : {sujet}")
            return
        mail = base.Forward() if base is not None else self.app.CreateItem(0)
        mail.To = a or ""
        try:
            mail.Recipients.ResolveAll()  # sinon le destinataire reste sans adresse et le brouillon est « introuvable »
        except Exception:
            pass
        mail.Subject = sujet
        ancien = mail.HTMLBody if base is not None else ""
        # relance : Forward() de l'Outlook classique y met déjà ta signature automatique (repère « _MailAutoSig »),
        # juste au-dessus du mail d'origine : ne pas en ajouter une deuxième
        signature = "" if "_MailAutoSig" in ancien else commun.signature_mail(outlook.CFG.get("signature_html"))
        mail.HTMLBody = (f"<div style='font-family:Calibri,Arial,sans-serif;font-size:11pt'>{corps_html}</div>"
                         f"<br>{signature}{ancien}")
        for p in pieces:
            if outlook.P(p).exists():
                mail.Attachments.Add(str(outlook.P(p)))
        if envoi_differe:
            mail.DeferredDeliveryTime = envoi_differe
        nom = outlook.etiquette_a_trouver()
        if nom and outlook.est_a_trouver(re.sub(r".*<|>.*", "", a or "")):
            self._categorie_existe(nom)
            mail.Categories = nom   # repérer d'un coup d'œil les brouillons dont l'adresse reste à trouver
        mail.Save()

    def _categorie_existe(self, nom):
        """Ajoute la catégorie à la liste d'Outlook (sinon elle s'affiche sans couleur)."""
        try:
            if not any(c.Name == nom for c in self.ns.Categories):
                self.ns.Categories.Add(nom, 2)   # 2 = orange
        except Exception:
            pass

    def etiqueter_brouillons(self):
        """Catégorie « Adresse à trouver » ajoutée aux brouillons sans vraie adresse, retirée de ceux qui l'ont
        reçue (réglage messagerie.etiquette_a_trouver). Renvoie (ajoutés, retirés)."""
        nom = outlook.etiquette_a_trouver()
        if not nom or commun.ESSAI:
            return 0, 0
        self._categorie_existe(nom)
        sep, compte = outlook._separateur_liste(), [0, 0]
        for it in self.ns.GetDefaultFolder(16).Items:
            try:
                a_trouver = any(outlook.est_a_trouver(self._addr(r)) for r in it.Recipients)
                nouvelles = outlook.categories_modifiees(it.Categories, nom, a_trouver, sep)
                if nouvelles is not None:
                    it.Categories = nouvelles
                    it.Save()
                    compte[0 if a_trouver else 1] += 1
            except Exception:
                pass
        return tuple(compte)
