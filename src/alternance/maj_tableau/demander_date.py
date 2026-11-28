from datetime import date


def demander_date(defaut=None):
    defaut = defaut or date.today()
    r = input(f"   Date (jj/mm, Entrée = {defaut:%d/%m}) > ").strip()
    if not r:
        return defaut
    try:
        j, m = map(int, r.replace("-", "/").split("/")[:2])
        d = date(date.today().year, m, j)
        return d if d <= date.today() else date(d.year - 1, m, j)
    except Exception:
        print("   Date illisible, je prends", f"{defaut:%d/%m}")
        return defaut
