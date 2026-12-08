from collections import Counter
from datetime import date
import commun
import re
from suivi import lecture


class Passage:
    """Ce qu'une lecture de la messagerie a rassemblé, et ce qu'elle a changé (bilan, relances dues)."""
    def __init__(self, suivi, ol):
        self.suivi, self.ol = suivi, ol
        self.jours = self._jours()
        n = self._jours_depuis(self.jours)
        self.envois = ol.envois(n)
        moi = lecture.mes_adresses(ol)   # tes propres mails (relances…) ne sont pas des réponses
        self.recus = [m for m in ol.recus(n) if (m["de"] or "").lower() not in moi and not lecture.transfert_rate(m)]
        self._envois_complets = None if commun.DEPUIS else self.envois
        self.brouillons = ol.destinataires_brouillons()
        self.programmes = ol.programmes()
        if commun.GARDE:  # Outlook a répondu : la suite (le modèle) peut prendre le temps qu'il faut
            commun.GARDE.cancel()
        self.ndr = [m for m in self.recus if "REPORT" in m["classe"].upper() or re.search(lecture.NON_REMIS, m["sujet"], re.I)]
        self.aujourd_hui = date.today()
        self.a_relancer = []
        self.bilan = Counter()   # ce que ce passage a changé, résumé à la fin
        # chaque domaine compté une fois par ligne (une ligne peut avoir plusieurs adresses du même domaine)
        self.nb_domaines = Counter(d for r in suivi.rows() for d in {lecture.domaine(a) for a in lecture.adresses(suivi.get(r, "Email"))})
        # mots du nom propres à une seule entreprise du tableau (réponse depuis une adresse personnelle)
        self.distinctifs = lecture.mots_distinctifs([suivi.get(r, "Entreprise") for r in suivi.rows()])
        self.par_contenu = lecture.reconnus_par_le_contenu(suivi, self.recus, self.ndr, lecture.STATUTS_ACTIFS)
        self.rattaches = set()   # id des mails rattachés à une ligne (les autres : candidatures faites ailleurs ?)

    @staticmethod
    def _jours_depuis(jours):
        """Mails envoyés et reçus : depuis la date choisie au lancement (--depuis, ex. le lundi de la semaine),
        sinon toute la période suivie (voir _jours)."""
        if not commun.DEPUIS:
            return jours
        lecture.say(f"   Mails envoyés et reçus lus depuis le {commun.DEPUIS:%d/%m/%Y}")
        return max(1, (date.today() - commun.DEPUIS).days + 1)

    @staticmethod
    def envois_vers(envois, mails):
        """Mails envoyés à l'une des adresses de la candidature, du plus ancien au plus récent (un mail envoyé à
        deux de ses adresses n'est compté qu'une fois)."""
        vus = {}
        for a in mails:
            for e in envois.get(a, []):
                vus.setdefault((e[0], e[1]), e)
        return sorted(vus.values(), key=lambda x: x[0])

    def envois_complets(self):
        """Envois de toute la période suivie, lus seulement si une relance due a son mail d'origine avant la date
        choisie (il faut ce mail pour le transférer sous la relance)."""
        if self._envois_complets is None:
            lecture.say("   Relance due d'une candidature plus ancienne : lecture des mails envoyés plus anciens...")
            self._envois_complets = self.ol.envois(self.jours)
        return self._envois_complets

    def _jours(self):
        """On ne remonte pas plus loin que la plus ancienne candidature encore en cours (15 à 120 jours)."""
        s = self.suivi
        actives = [lecture.as_date(s.get(r, "Date envoi")) or lecture.as_date(s.get(r, "Date ajout")) for r in s.rows()
                   if (s.get(r, "Statut") or "").startswith(("Brouillon", "Candidaté", "Relance"))]
        actives = [d for d in actives if d]
        return min(120, max(15, (date.today() - min(actives)).days + 3)) if actives else 15
