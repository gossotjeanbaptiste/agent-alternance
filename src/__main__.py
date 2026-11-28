"""python src : point d'entrée unique de LMAgent (son code est dans src/lmagent/ ; c'est lui qui devient LMAgent.exe).
python lmagent.py (le lanceur gardé à la racine du projet) passe par ici."""
import sys

import lmagent

if __name__ == "__main__":
    sys.exit(lmagent.main())
