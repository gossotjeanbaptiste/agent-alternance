import importation_adresses


def _message(notees, envoyees, refus):
    """Bilan de l'import pour la page : adresses notées (dont marquées envoyées), lignes refusées (les premières
    détaillées : « ligne 12 (Pixelo) : raison »). Le réadressage des brouillons est ajouté par l'interface."""
    parties = [f"{notees} adresse(s) notée(s)"]
    if envoyees:
        parties.append(f"dont {envoyees} marquée(s) envoyée(s) (relance prévue)")
    message = ", ".join(parties) + "."
    if notees - envoyees:
        message += " Les autres passent en « Brouillon »."
    if refus:
        details = "; ".join(refus[:importation_adresses.DETAILS_MAX])
        reste = len(refus) - importation_adresses.DETAILS_MAX
        message += f" {len(refus)} ligne(s) laissée(s) de côté : {details}" + (f" (et {reste} autre(s))" if reste > 0 else "") + "."
    return message
