"""Conversion d'un texte en slug (identifiant lisible pour une URL).

Le module expose une seule fonction, ``slugify(texte)``, qui transforme une
chaîne en slug : uniquement des lettres ASCII minuscules et des chiffres,
séparés par des tirets.

Translittération : certaines lettres n'ont pas de décomposition Unicode et
sont remplacées avant la suppression des accents :

- ``œ`` → ``oe`` (et ``Œ`` → ``oe``) ;
- ``æ`` → ``ae`` (et ``Æ`` → ``ae``) ;
- ``ß`` → ``ss`` (et ``ẞ`` → ``ss``) ;
- ``ø`` → ``o`` (et ``Ø`` → ``o``).

Les autres lettres accentuées perdent leurs accents (``é`` → ``e``). Les
caractères qui ne sont ni des lettres ni des chiffres ASCII, une fois ces
étapes faites, sont traités comme des séparateurs.

Comportement : la fonction ne lève ``TypeError`` que si l'argument n'est pas
une chaîne. Une chaîne sans lettre ni chiffre donne une chaîne vide.
"""

import re
import unicodedata

# Lettres sans décomposition Unicode, translittérées avant la suppression des
# accents. Les clés sont en minuscules : le texte est mis en minuscules avant
# la recherche, donc les majuscules équivalentes sont couvertes.
TRANSLITERATION = {
    "œ": "oe",
    "æ": "ae",
    "ß": "ss",
    "ø": "o",
}


def slugify(texte: str) -> str:
    """Retourne le slug du texte : minuscules ASCII, mots séparés par des tirets.

    Les lettres accentuées perdent leurs accents, les ligatures et lettres
    translittérées (voir TRANSLITERATION) sont remplacées. Les suites de
    caractères autres que lettres ou chiffres ASCII deviennent un tiret ; les
    tirets en début et fin sont supprimés.

    >>> slugify("Héllo, Wörld !")
    'hello-world'
    >>> slugify("Œuvre ßtraße")
    'oeuvre-sstrasse'
    """
    if not isinstance(texte, str):
        raise TypeError("slugify attend une chaîne, reçu "
                        f"{type(texte).__name__}")
    minuscules = texte.lower()
    translitere = "".join(TRANSLITERATION.get(c, c) for c in minuscules)
    # Décompose les caractères accentués puis supprime les marques diacritiques.
    normalise = unicodedata.normalize("NFKD", translitere)
    sans_accents = "".join(c for c in normalise if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "-", sans_accents).strip("-")
