import unittest

from slugify import slugify


class SlugifyTests(unittest.TestCase):
    def test_texte_simple(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_accents_supprimes(self):
        self.assertEqual(slugify("Héllo Wörld à côté"), "hello-world-a-cote")

    def test_ponctuation_et_espaces_multiples(self):
        self.assertEqual(slugify("  Bonjour,   le monde !!  "), "bonjour-le-monde")

    def test_tirets_en_bordure_supprimes(self):
        self.assertEqual(slugify("---abc---"), "abc")

    def test_chiffres_conserves(self):
        self.assertEqual(slugify("Version 2.0"), "version-2-0")

    def test_chaine_vide(self):
        self.assertEqual(slugify(""), "")

    def test_uniquement_symboles(self):
        self.assertEqual(slugify("!!! ???"), "")

    def test_type_invalide(self):
        with self.assertRaises(TypeError):
            slugify(42)


if __name__ == "__main__":
    unittest.main()
