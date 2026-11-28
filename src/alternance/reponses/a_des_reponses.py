import reponses as reponses_paquet


def a_des_reponses(d):
    return bool(d) and any(d.get(cle) for cle, _, _ in reponses_paquet.QUESTIONS)
