import json
import unittest
from dataclasses import FrozenInstanceError
from livre import Livre


class TestLivre(unittest.TestCase):
    def setUp(self):
        self.l = Livre("1984", "George Orwell", 1949, 9.90)

    def test_to_json(self):
        self.assertEqual(self.l.to_json(),
                         '{"titre": "1984", "auteur": "George Orwell", "annee": 1949, "prix": 9.9}')

    def test_immuable(self):
        with self.assertRaises(FrozenInstanceError):
            self.l.prix = 1

    def test_egalite_et_hash(self):
        self.assertEqual(self.l, Livre("1984", "George Orwell", 1949, 9.90))
        self.assertEqual(len({self.l, Livre("1984", "George Orwell", 1949, 9.90)}), 1)

    def test_promo(self):
        p = self.l.promo(5)
        self.assertEqual(p.prix, 5)
        self.assertEqual(self.l.prix, 9.90)
        self.assertIsNot(p, self.l)

    def test_from_json_aller_retour(self):
        self.assertEqual(Livre.from_json(self.l.to_json()), self.l)

    def test_from_json_invalide(self):
        with self.assertRaises(json.JSONDecodeError):
            Livre.from_json("pas du json")
        with self.assertRaises(TypeError):
            Livre.from_json('{"titre": "x"}')

    def test_tri_par_prix(self):
        a, b = Livre("A", "x", 2000, 20), Livre("B", "y", 1990, 5)
        self.assertEqual(sorted([a, b]), [b, a])
        self.assertTrue(b < a)

    def test_pas_de_dict(self):  # slots=True
        self.assertFalse(hasattr(self.l, "__dict__"))


if __name__ == "__main__":
    unittest.main()
