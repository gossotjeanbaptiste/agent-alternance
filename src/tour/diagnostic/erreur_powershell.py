import html
import re


def erreur_powershell(r):
    """Message lisible d'un script PowerShell lancé par SSH : les erreurs, sans le bruit « #< CLIXML » (progression)."""
    if r is None:
        return "pas de réponse SSH (tour éteinte, en veille ou injoignable)"
    err = r.stderr or ""
    if "CLIXML" in err:
        lignes = re.findall(r'<S S="Error">(.*?)</S>', err, flags=re.S)
        err = " ".join(html.unescape(l).replace("_x000D__x000A_", " ") for l in lignes)
    err = " ".join(err.split())
    return err[:300] or f"le script s'est arrêté sans message (code {r.returncode})"
