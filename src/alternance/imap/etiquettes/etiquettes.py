import commun
import re
from imap import etiquettes


class Etiquettes:
    def _libelle_gmail(self):
        """Libellé prêt pour une commande IMAP (encodé, entre guillemets), ou "" (réglage vide, pas Gmail)."""
        nom = etiquettes.etiquette_a_trouver()
        if not nom or "X-GM-EXT-1" not in getattr(self.cx, "capabilities", ()):
            return ""
        libelle = etiquettes._entre_guillemets(etiquettes.utf7_imap(nom))
        if not getattr(self, "_libelle_cree", False):
            try:
                self.cx.create(libelle)   # déjà là : le serveur répond NO, sans conséquence
            except Exception:
                pass
            self._libelle_cree = True
        return libelle

    def _poser(self, uids, libelle, ajouter=True):
        d = self.dossiers["brouillons"]

        def faire():
            self._choisir(d, lecture_seule=False)
            self.cx.uid("STORE", ",".join(uids), "+X-GM-LABELS" if ajouter else "-X-GM-LABELS", f"({libelle})")
        self._avec_reprise(faire)

    def etiqueter_brouillon(self, reponse_append):
        """Libellé sur le brouillon qui vient d'être déposé (UID donné par le serveur : « APPENDUID v uid »)."""
        try:
            libelle = self._libelle_gmail()
            if not libelle:
                return
            texte = b" ".join(x for x in (reponse_append or [b""]) if isinstance(x, bytes))
            m = re.search(rb"APPENDUID \d+ (\d+)", texte)
            if m:
                self._poser([m.group(1).decode()], libelle)
            else:
                self.etiqueter_brouillons()
        except Exception as e:
            etiquettes.say(f"   ⚠️ Étiquette « {etiquettes.etiquette_a_trouver()} » non posée ({e}) : le brouillon est bien là")

    def etiqueter_brouillons(self):
        """Remet les libellés d'aplomb sur tous les brouillons. Renvoie (ajoutés, retirés)."""
        if commun.ESSAI:
            return 0, 0
        try:
            libelle = self._libelle_gmail()
            if not libelle:
                return 0, 0
            d = self.dossiers["brouillons"]
            a_trouver = {uid for uid, h in self._entetes(d, "ALL", ["TO", "CC"])
                         if any(etiquettes.est_a_trouver(a) for a in etiquettes._adresses(h.get("To"), h.get("Cc")))}
            def chercher():
                self._choisir(d)
                return self.cx.uid("SEARCH", None, "X-GM-LABELS", libelle)
            _, data = self._avec_reprise(chercher)
            portent = set((data[0] or b"").decode().split()) if data else set()
            ajouter, retirer = sorted(a_trouver - portent), sorted(portent - a_trouver)
            if ajouter:
                self._poser(ajouter, libelle)
            if retirer:
                self._poser(retirer, libelle, ajouter=False)
            return len(ajouter), len(retirer)
        except Exception as e:
            etiquettes.say(f"   ⚠️ Étiquettes « {etiquettes.etiquette_a_trouver()} » non mises à jour ({e})")
            return 0, 0
