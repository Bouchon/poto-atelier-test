"""Conversion d'un texte en slug (identifiant lisible pour une URL)."""

import re
import unicodedata


def slugify(texte: str) -> str:
    """Retourne une version en minuscules, sans accents, du texte.

    Les suites de caractères autres que lettres ou chiffres ASCII sont
    remplacées par un tiret ; les tirets en début et fin sont supprimés.

    >>> slugify("Héllo, Wörld !")
    'hello-world'
    """
    if not isinstance(texte, str):
        raise TypeError("slugify attend une chaîne, reçu "
                        f"{type(texte).__name__}")
    # Décompose les caractères accentués puis supprime les marques diacritiques.
    normalise = unicodedata.normalize("NFKD", texte)
    sans_accents = "".join(c for c in normalise if not unicodedata.combining(c))
    minuscules = sans_accents.lower()
    return re.sub(r"[^a-z0-9]+", "-", minuscules).strip("-")
