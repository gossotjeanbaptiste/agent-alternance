import re


def est_adresse(mail):
    return bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[a-z]{2,}", (mail or "").strip().lower()))
