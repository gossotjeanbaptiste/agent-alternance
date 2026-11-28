from dataclasses import dataclass


@dataclass
class Lu:
    """Ce qu'on a tiré d'un mail. type : automatique (accusé de réception) | entretien | disponibilites | positive | refus |
    transmise | autre | echec (candidature pas partie) ; plateforme : par où la candidature a été faite."""
    entreprise: str
    type: str
    plateforme: str
    poste: str = ""
    lieu: str = ""
    resume: str = ""
