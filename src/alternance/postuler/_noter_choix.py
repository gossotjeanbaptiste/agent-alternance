from datetime import date
import postuler


def _noter_choix(s, row, r):
    """Note le choix dans le tableau (envoyée, abandonnée, ou passée). Renvoie 1 si la candidature est envoyée."""
    if r == "o":
        fait = postuler.C_LBA if s.get(row, "Statut") == postuler.LBA else postuler.C_FORMULAIRE
        s.set(row, "Statut", fait)
        s.set(row, "Date envoi", date.today())
        s.set(row, "Dernière action", date.today())
        canal = "La Bonne Alternance" if fait == postuler.C_LBA else "du site de l'entreprise"
        s.set(row, "Notes", f"Candidature via le formulaire {canal}. {s.get(row, 'Notes') or ''}".strip())
        print(f"   ✅ Noté : {fait}.")
        return 1
    if r == "a":
        s.set(row, "Statut", "Abandonné")
        print("   Noté : Abandonné.")
        return 0
    print("   Passée (elle reste à faire).")
    return 0
