from email.message import EmailMessage
from email.utils import formatdate
from email.utils import make_msgid
import commun
import html
import imaplib
import re
import time
from imap import brouillons


class Brouillons:
    def supprimer_brouillons(self, adresse):
        """Met à la corbeille les brouillons adressés à cette adresse. Renvoie leur nombre."""
        cibles = set(brouillons.adresses(adresse))          # une ou plusieurs adresses (« a@x.fr; b@x.fr »)
        if not cibles or commun.ESSAI:
            return 0
        d = self.dossiers["brouillons"]
        uids = self._brouillons_vers(cibles)
        if not uids:
            return 0
        self._a_la_corbeille(d, uids)
        return len(uids)

    def _brouillons_vers(self, cibles):
        """Numéros (UID) des brouillons adressés (À ou Cc) à l'une des adresses cibles."""
        return [uid for uid, h in self._entetes(self.dossiers["brouillons"], "ALL", ["TO", "CC"])
                if cibles & set(brouillons._adresses(h.get("To"), h.get("Cc")))]

    def _a_la_corbeille(self, d, uids):
        """Met ces mails du dossier d à la corbeille (sans MOVE : copie puis effacement)."""
        self._choisir(d, lecture_seule=False)
        lot = ",".join(uids)
        corbeille = self.dossiers.get("corbeille")
        if corbeille:
            typ, _ = self.cx.uid("MOVE", lot, corbeille)
            if typ != "OK":  # serveur sans MOVE : copie dans la corbeille puis effacement
                self.cx.uid("COPY", lot, corbeille)
                corbeille = None
        if not corbeille:
            self.cx.uid("STORE", lot, "+FLAGS", "(\\Deleted)")
            self.cx.expunge()

    def readresser_brouillons(self, ancienne, nouvelle):
        """Brouillons adressés à ancienne (« … (adresse à trouver) ») réadressés à nouvelle (une ou plusieurs
        adresses). IMAP ne modifie pas un mail : copie identique (lettre, pièces jointes) avec le nouveau « To »
        déposée dans Brouillons, puis l'ancien à la corbeille — seulement si la copie est déposée. Renvoie leur nombre."""
        cibles, dest = set(brouillons.adresses(ancienne)), brouillons.adresses(nouvelle)
        if not cibles or not dest or commun.ESSAI:
            return 0
        d, faits = self.dossiers["brouillons"], []
        for uid in self._brouillons_vers(cibles):
            def lire():
                self._choisir(d)
                return self.cx.uid("fetch", uid, "(BODY.PEEK[])")
            brut = next((b[1] for b in self._avec_reprise(lire)[1] or [] if isinstance(b, tuple)), b"")
            if not brut:
                continue
            copie = brouillons._avec_destinataire(brut, ", ".join(dest))
            typ, _ = self._avec_reprise(lambda: self.cx.append(d, "(\\Draft)", imaplib.Time2Internaldate(time.time()), copie))
            if typ == "OK":
                faits.append(uid)
        if faits:
            self._a_la_corbeille(d, faits)
        return len(faits)

    def _citer(self, base):
        """Relance : le mail d'origine cité en dessous (HTML) et ses pièces jointes [(nom, type, données)]."""
        orig = base.message()
        h = base.entetes
        cite = ("<br><div style='border-top:1px solid #ccc;padding-top:8px;color:#555'>"
                "---------- Message transféré ----------<br>"
                f"<b>De :</b> {html.escape(self.adresse)}<br>"
                f"<b>Date :</b> {html.escape(str(h.get('Date', '')))}<br>"
                f"<b>Objet :</b> {html.escape(base.Subject)}<br>"
                f"<b>À :</b> {html.escape(brouillons._decoder(h.get('To')))}<br><br>"
                f"{brouillons._texte_en_html(orig)}</div>")
        pieces = [(part.get_filename() or "piece_jointe", part.get_content_type(), part.get_payload(decode=True))
                  for part in orig.iter_attachments()]
        return cite, pieces

    def brouillon(self, a, sujet, corps_html, pieces=(), envoi_differe=None, base=None):
        if commun.ESSAI:
            brouillons.say(f"   [essai] brouillon -> {a or '(sans destinataire)'} : {sujet}")
            return
        brut = self._message(a, sujet, corps_html, pieces, base).as_bytes()
        rep = self._avec_reprise(lambda: self.cx.append(self.dossiers["brouillons"], "(\\Draft)",
                                                        imaplib.Time2Internaldate(time.time()), brut))
        if brouillons.est_a_trouver((brouillons._adresses(a) or [""])[0]):
            self.etiqueter_brouillon(rep[1] if isinstance(rep, tuple) and len(rep) > 1 else None)

    def _message(self, a, sujet, corps_html, pieces, base):
        """Le mail du brouillon : texte et HTML, signature, mail d'origine cité (relance), pièces jointes."""
        msg = EmailMessage()
        msg["From"] = self.adresse
        if a:
            msg["To"] = ", ".join(x.strip() for x in a.split(";") if x.strip())   # « a; b » -> « a, b » (RFC 5322)
        msg["Subject"] = sujet
        msg["Date"] = formatdate(localtime=True)
        msg["Message-ID"] = make_msgid()
        corps = f"<div style='font-family:Calibri,Arial,sans-serif;font-size:11pt'>{corps_html}</div><br>{commun.signature_mail(self.fichier_signature)}"
        a_joindre = []
        if base is not None:  # relance : le mail d'origine est cité en dessous, avec ses pièces jointes
            cite, a_joindre = self._citer(base)
            corps += cite
        texte = re.sub(r"<[^>]+>", "", corps.replace("<br>", "\n").replace("</p>", "\n\n"))
        msg.set_content(html.unescape(texte))
        msg.add_alternative(f"<html><body>{corps}</body></html>", subtype="html")
        for p in pieces:
            if brouillons.P(p).exists():
                a_joindre.append((brouillons.P(p).name, "application/pdf" if brouillons.P(p).suffix.lower() == ".pdf"
                                  else "application/octet-stream", brouillons.P(p).read_bytes()))
        for nom, typ, donnees in a_joindre:
            if donnees:
                principal, _, sous = typ.partition("/")
                msg.add_attachment(donnees, maintype=principal, subtype=sous or "octet-stream", filename=nom)
        return msg
