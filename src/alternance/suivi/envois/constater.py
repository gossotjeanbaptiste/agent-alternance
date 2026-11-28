from suivi import envois


def constater(p, l):
    if l.mes_envois:
        envois._envoi_constate(p, l)
    envois._brouillon_de_relance(p, l)
