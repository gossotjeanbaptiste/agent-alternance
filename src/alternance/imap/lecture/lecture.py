from datetime import datetime
from datetime import timedelta
import email.policy
import re
from imap import lecture


class Lecture:
    def envois(self, jours=120):
        """{adresse: [(date, sujet, mail), ...]} des mails envoyés."""
        d = self.dossiers["envoyes"]
        res = {}
        lus = self._entetes(d, self._depuis(jours), ["TO", "CC", "DATE", "SUBJECT"])
        for uid, h in lus:
            t = lecture._date_locale(h.get("Date"))
            if not t:
                continue
            mail = lecture.MailImap(self, d, uid, h)
            for a in lecture._adresses(h.get("To"), h.get("Cc")):
                res.setdefault(a, []).append((t, mail.Subject, mail))
        lecture.say(f"   {len(lus)} mails envoyés lus ({jours} derniers jours)")
        return res

    def recus(self, jours=120):
        """Mails reçus (avec les avis de non-remise), gardés en cache."""
        mini = datetime.now() - timedelta(days=jours)
        if self._cache_recus and self._cache_recus[0] <= mini:
            return [m for m in self._cache_recus[1] if m["date"] >= mini]
        out = []
        for uid, h in self._entetes("INBOX", self._depuis(jours), ["FROM", "DATE", "SUBJECT", "CONTENT-TYPE"]):
            t = lecture._date_locale(h.get("Date"))
            if not t or t < mini:
                continue
            de = (lecture._adresses(h.get("From")) or [""])[0]
            ndr = "report" in (h.get("Content-Type") or "").lower() or \
                re.match(r"(mailer-daemon|postmaster)@", de)
            out.append(lecture.Recu(lecture.MailImap(self, "INBOX", uid, h), id=uid, date=t, sujet=lecture._decoder(h.get("Subject")),
                            classe="REPORT.NDR" if ndr else "IPM.Note", de="" if ndr else de))
        out.sort(key=lambda m: m["date"], reverse=True)
        lecture.say(f"   {len(out)} mails reçus lus ({jours} derniers jours)")
        self._cache_recus = (mini, out)
        return out

    def destinataires_brouillons(self):
        return {a for _, h in self._entetes(self.dossiers["brouillons"], "ALL", ["TO", "CC"])
                for a in lecture._adresses(h.get("To"), h.get("Cc"))}

    def programmes(self):
        """{adresse: None} des mails programmés (Gmail seulement ; l'heure prévue n'est pas lisible)."""
        if "tous" not in self.dossiers:
            return {}
        try:
            lus = self._entetes(self.dossiers["tous"], ("X-GM-RAW", '"in:scheduled"'), ["TO", "CC"])
        except Exception:
            return {}  # pas Gmail : on garde la supposition (voit_programmes reste False)
        self.voit_programmes = True
        return {a: None for _, h in lus for a in lecture._adresses(h.get("To"), h.get("Cc"))}

    def textes_brouillons(self):
        """[(sujet, texte, [destinataires])] des brouillons (pour la page « À postuler »)."""
        return self._avec_reprise(self._textes_brouillons)

    def _textes_brouillons(self):
        # En-têtes de tous les brouillons, puis le texte des seuls brouillons pas encore lus (lecture.TEXTES : un
        # brouillon IMAP ne change pas sous le même numéro, le modifier en crée un nouveau). Gmail met ~40 ms par
        # brouillon à rendre son texte : ~10 s pour 230 brouillons, ~1 s quand ils sont déjà connus.
        entetes = self._entetes_sans_reprise(self.dossiers["brouillons"], "ALL", ["SUBJECT", "TO", "CC"])
        cles = {u: (self.adresse, u, h.get("Subject") or "", h.get("To") or "", h.get("Cc") or "") for u, h in entetes}
        connus = lecture.TEXTES
        a_lire = [u for u, _ in entetes if cles[u] not in connus]
        for u, texte in (self._textes_de(a_lire) if a_lire else {}).items():
            connus[cles[u]] = texte
        for cle in [c for c in connus if c[0] == self.adresse and c not in cles.values()]:
            del connus[cle]   # brouillons envoyés ou supprimés
        return [(lecture._decoder(h.get("Subject")).strip(), connus.get(cles[u], ""), lecture._adresses(h.get("To"), h.get("Cc")))
                for u, h in entetes]

    def _textes_de(self, uids):
        """{uid: texte} des brouillons donnés : structure, puis seulement leur partie texte, par lots (un
        aller-retour par mail coûtait ~0,8 s chacun ; le début de chaque mail, 200 Ko, ramenait surtout les
        pièces jointes — CV, calendrier — : ~45 s pour 230 brouillons)."""
        parties, textes = self._parties_brouillons(uids), {}
        for section in {p[0] for p in parties.values()}:
            uids = [u for u, p in parties.items() if p[0] == section]
            for u, contenu in self._lire_par_lots(uids, f"BODY.PEEK[{section}]").items():
                _, sous_type, encodage, jeu = parties[u]
                tete = f"Content-Type: text/{sous_type}; charset={jeu}\r\nContent-Transfer-Encoding: {encodage}\r\n\r\n"
                textes[u] = lecture._texte(email.message_from_bytes(tete.encode() + contenu, policy=email.policy.default))
        reste = [u for u in uids if u not in textes]   # structure illisible : début du mail, comme avant
        for u, brut in self._lire_par_lots(reste, "BODY.PEEK[]<0.200000>").items():
            textes[u] = lecture._texte(email.message_from_bytes(brut, policy=email.policy.default))
        return textes

    def _parties_brouillons(self, uids):
        """{uid: (section, sous-type, encodage, jeu de caractères)} de la partie texte des brouillons donnés
        (text/plain d'abord, sinon text/html), d'après leur structure (BODYSTRUCTURE, quelques octets par mail)."""
        rep = []
        for i in range(0, len(uids), 200):
            rep += self.cx.uid("fetch", ",".join(uids[i:i + 200]), "(UID BODYSTRUCTURE)")[1] or []
        texte, res = lecture._reponse_en_texte(rep), {}
        for m in re.finditer(r"UID (\d+) BODYSTRUCTURE ", texte):
            parties = lecture._parties_texte(lecture._structure(texte[m.end():]))
            choix = next((p for p in parties if p[1] == "plain"), None) or next((p for p in parties if p[1] == "html"), None)
            if choix:
                res[m.group(1)] = choix
        return res

    def _lire_par_lots(self, uids, partie):
        """{uid: contenu} de la partie demandée (« BODY.PEEK[1.1] »…) des mails donnés, 200 par requête."""
        res = {}
        for i in range(0, len(uids), 200):
            _, rep = self.cx.uid("fetch", ",".join(uids[i:i + 200]), f"(UID {partie})")
            res.update(lecture._par_uid(rep))
        return res
