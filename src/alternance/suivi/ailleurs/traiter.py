import reglages
from suivi import ailleurs


def traiter(p):
    """Mails reçus non rattachés à une ligne : accusés de réception et réponses de candidatures faites ailleurs."""
    if not reglages.valeur("suivi_ailleurs.actif"):
        return
    lus = ailleurs._deja_lus()
    deja, compte = set(lus), {"modele": 0, "attente": 0}
    adresses, ignores = ailleurs._deja_connus(p)
    for m in sorted(p.recus, key=lambda x: x["date"]):
        if id(m) in p.rattaches or not m["de"] or m in p.ndr or ailleurs._cle(m) in deja \
                or m["de"].lower() in adresses or ailleurs.domaine(m["de"]) in ignores:
            continue
        lu = ailleurs._lire_un_mail(m, compte)
        if lu is ...:
            continue
        deja.add(ailleurs._cle(m))
        lus.append(ailleurs._cle(m))
        if lu is None:
            continue
        row = ailleurs._ligne(p.suivi, lu, m["date"].date())
        if row is None:
            ailleurs._ajouter(p, m, lu)
        else:
            ailleurs._mettre_a_jour(p, row, m, lu)
    ailleurs._noter_lus(lus)
    if compte["attente"]:
        ailleurs.say(f"   ⏳ {compte['attente']} mail(s) de candidature pas encore lu(s) (modèle injoignable, ou plus de {ailleurs.MAX_MODELE} "
            "à lire) : ils le seront au prochain passage")
