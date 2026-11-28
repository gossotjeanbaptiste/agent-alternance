import ast
import json
import re


def lire_json(txt):
    """JSON d'une réponse du modèle, en tolérant ses erreurs habituelles : bloc ```json, texte autour,
    virgule avant } ou ], retour à la ligne dans un texte, guillemets typographiques, apostrophes autour des clés.
    Lève ValueError (avec un extrait) si la réponse reste illisible."""
    t = re.sub(r"^```(json)?|```$", "", (txt or "").strip(), flags=re.M).strip()
    m = re.search(r"[\[{][\s\S]*[\]}]", t)
    t = m.group(0) if m else t
    essais = [t]
    sans_virgule = re.sub(r",\s*([}\]])", r"\1", t)                     # { "a": "x", }  ->  { "a": "x" }
    essais.append(sans_virgule)
    essais.append(sans_virgule.replace("“", '"').replace("”", '"').replace("„", '"'))
    for e in essais:
        try:
            return json.loads(e, strict=False)                          # strict=False : retours à la ligne permis
        except ValueError:
            pass
    try:                                                                # {'a': 'x'} : syntaxe Python
        v = ast.literal_eval(sans_virgule)
        if isinstance(v, (dict, list)):
            return v
    except (ValueError, SyntaxError):
        pass
    extrait = " ".join(t.split())[:200]
    raise ValueError(f"réponse du modèle illisible (JSON invalide) : « {extrait}… »")
