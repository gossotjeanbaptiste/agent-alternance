import re
import unicodedata


def norm(s):
    s = unicodedata.normalize("NFKD", str(s or "")).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\b(sas|sarl|sa|eurl|sasu|groupe|group)\b", "", s)
    return re.sub(r"[^a-z0-9]", "", s)
