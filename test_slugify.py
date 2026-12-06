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

    def test_ligature_oe_translitteree(self):
        self.assertEqual(slugify("Œuvre"), "oeuvre")
        self.assertEqual(slugify("cœur"), "coeur")

    def test_ligature_ae_translitteree(self):
        self.assertEqual(slugify("Æsop"), "aesop")
        self.assertEqual(slugify("encyclopædia"), "encyclopaedia")

    def test_eszett_translitere(self):
        self.assertEqual(slugify("ß"), "ss")
        self.assertEqual(slugify("Straße"), "strasse")
        self.assertEqual(slugify("ẞ"), "ss")

    def test_o_barre_translitere(self):
        self.assertEqual(slugify("Ø"), "o")
        self.assertEqual(slugify("Søren øl"), "soren-ol")

    def test_majuscules_equivalentes_translitterees(self):
        self.assertEqual(slugify("ÆØÅ"), "aeoa")
        self.assertEqual(slugify("ŒUVRE"), "oeuvre")

    def test_accents_hors_table_inchanges(self):
        # Les lettres absentes de la table gardent le comportement NFKD.
        self.assertEqual(slugify("Å"), "a")

    def test_non_latin_ignore(self):
        # Les caractères hors ASCII sans décomposition deviennent des séparateurs.
        # Le préfixe non latin et l'espace forment un seul tiret, retiré en bordure.
        self.assertEqual(slugify("日本語 test"), "test")


if __name__ == "__main__":
    unittest.main()
