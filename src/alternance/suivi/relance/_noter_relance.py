from suivi import relance


def _noter_relance(suivi, row, ent, nb, quand):
    """Tableau : relance n° nb en brouillon, à planifier à « quand » ; conseil de programmation dans le journal."""
    suivi.set(row, "Statut", "Relance en brouillon")
    suivi.set(row, "Nb relances", nb)
    suivi.set(row, "Notes", f"Relance {nb} en brouillon, à planifier le {quand:%d/%m à %H:%M}. "
                            f"{suivi.get(row, 'Notes') or ''}".strip())
    ou = ("dans Gmail (flèche à côté d'Envoyer → Programmer l'envoi)" if relance.type_messagerie() == "imap"
          else "dans le nouvel Outlook (Envoyer → Planifier l'envoi)")
    relance.say(f"   📝 {ent} : relance {nb} en brouillon — à planifier {ou} pour le {quand:%a %d/%m à %H:%M}")
