# slugify

`slugify` convertit un texte en *slug* : un identifiant en minuscules ASCII,
dont les mots sont séparés par des tirets, utilisable dans une URL.

Le module `slugify.py` ne dépend que de la bibliothèque standard Python.

## Usage

```python
from slugify import slugify

slugify("Héllo Wörld à côté")   # 'hello-world-a-cote'
```

La fonction prend une seule chaîne `texte` et retourne une chaîne. Si
l'argument n'est pas une chaîne, elle lève `TypeError`.

```python
slugify(42)                     # TypeError: slugify attend une chaîne, reçu int
```

## Règles de conversion

1. Le texte est mis en minuscules.
2. Les lettres translittérées (voir ci-dessous) sont remplacées.
3. Les accents sont supprimés (décomposition Unicode NFKD, puis retrait des
   marques diacritiques).
4. Chaque suite de caractères qui ne sont pas des lettres ou chiffres ASCII
   (`a`–`z`, `0`–`9`) devient un tiret unique.
5. Les tirets en début et fin de chaîne sont supprimés.

## Exemples

| Entrée                    | Résultat              |
|---------------------------|-----------------------|
| `Hello World`             | `hello-world`         |
| `Héllo, Wörld !`          | `hello-world`         |
| `  Bonjour,   le monde !!  ` | `bonjour-le-monde` |
| `---abc---`               | `abc`                 |
| `Version 2.0`             | `version-2-0`         |
| `!!! ???`                 | `''` (chaîne vide)    |
| `''`                      | `''` (chaîne vide)    |

## Translittération

Certaines lettres n'ont pas de décomposition Unicode en lettres ASCII ; elles
sont donc remplacées avant la suppression des accents, selon la table
`TRANSLITERATION` de `slugify.py` :

| Lettre | Translittération |
|--------|------------------|
| `œ`    | `oe`             |
| `æ`    | `ae`             |
| `ß`    | `ss`             |
| `ø`    | `o`              |

La recherche se fait après passage en minuscules, donc les majuscules
équivalentes sont couvertes (`Œ` → `oe`, `ẞ` → `ss`, `Ø` → `o`).

```python
slugify("Œuvre")                # 'oeuvre'
slugify("Straße")               # 'strasse'
slugify("Søren øl")             # 'soren-ol'
slugify("Æsop")                 # 'aesop'
```

Les autres lettres accentuées ne sont pas dans la table : elles perdent
simplement leur accent (`Å` → `a`, `é` → `e`).

## Caractères non latins

Les caractères qui ne sont ni des lettres ASCII, ni des lettres avec
décomposition Unicode, ni des lettres de la table, sont traités comme des
séparateurs. Ils ne sont donc **pas** translittérés : ils disparaissent du slug.

```python
slugify("日本語 test")          # 'test'
slugify("café日本")             # 'cafe'
slugify("a日b")                 # 'a-b'
slugify("Привет мир")           # ''  (aucun caractère ASCII conservé)
```

Un texte entièrement non latin produit donc une chaîne vide. Si cela pose
problème pour votre usage, prévoyez un repli (par exemple un identifiant
généré) côté appelant.

## Limites

- Les caractères non latins sont supprimés, sans translittération : `日本語 test` → `test`.
- Seules les lettres de la table `TRANSLITERATION` sont translittérées ; les autres accents sont simplement retirés, et un argument non-chaîne lève `TypeError`.

## Tests

Les tests unitaires sont dans `test_slugify.py` :

```sh
python3 -m unittest -v test_slugify
```

Les exemples de la docstring sont vérifiés par doctest :

```sh
python3 -m doctest -v slugify.py
```

Lancez les tests sans `python3 -I` : ce flag retire le dossier courant de
`sys.path` et empêche l'import de `slugify` et `test_slugify`.

Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.
