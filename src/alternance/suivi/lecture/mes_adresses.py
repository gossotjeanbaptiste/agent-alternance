def mes_adresses(ol):
    """Tes propres adresses (comptes de la messagerie), en minuscules ; vide si la messagerie ne les donne pas.
    Un mail reçu qui vient de toi (relance, ou mail d'origine cité, rangé dans la boîte de réception) n'est jamais
    une réponse d'entreprise."""
    try:
        return {a.strip().lower() for a in ol.mes_adresses() if a and "@" in a}
    except Exception:
        return set()
