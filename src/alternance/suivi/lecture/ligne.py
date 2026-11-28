from suivi import lecture


class Ligne:
    """Une candidature du tableau pendant la lecture ; statut et dernière action suivent ce qui est constaté."""
    def __init__(self, suivi, row):
        self.row = row
        self.ent = suivi.get(row, "Entreprise")
        self.mails = lecture.adresses(suivi.get(row, "Email"))           # plusieurs adresses possibles (« a@x.fr; b@x.fr »)
        self.mail = self.mails[0] if self.mails else (suivi.get(row, "Email") or "").strip().lower()
        self.statut = suivi.get(row, "Statut") or ""
        if self.statut.startswith("Brouillon") and self.mails:  # adresse ajoutée à la main depuis
            self.statut = "Brouillon"
        # réponse qui n'a pas pu être classée (modèle injoignable) : on retente à ce passage
        self.a_reclasser = self.statut == "Réponse à lire" and \
            "classement impossible" in str(suivi.get(row, "Dernière réponse") or "")
        # candidature faite autrement (formulaire, La Bonne Alternance, LinkedIn…) : réponses suivies, sans relance
        self.hors_mail = self.statut in lecture.HORS_MAIL
        self.derniere = lecture.as_date(suivi.get(row, "Dernière action"))
        self.mes_envois, self.depuis = [], None
