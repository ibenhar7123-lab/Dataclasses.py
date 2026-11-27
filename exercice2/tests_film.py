import json
import unittest
from dataclasses import FrozenInstanceError
from film import Film, favoris_to_json, favoris_from_json


class TestFilm(unittest.TestCase):
    def setUp(self):
        self.f = Film("Pulp Fiction", "Quentin Tarantino", 1994, 8.9)

    # --- nominal
    def test_to_json(self):
        self.assertEqual(json.loads(self.f.to_json()),
                         {"titre": "Pulp Fiction", "realisateur": "Quentin Tarantino",
                          "annee": 1994, "note": 8.9})

    def test_est_classique(self):
        self.assertTrue(self.f.est_classique())
        self.assertTrue(Film("A", "B", 1999, 5).est_classique())
        self.assertFalse(Film("A", "B", 2000, 5).est_classique())

    def test_immuable_et_slots(self):
        with self.assertRaises(FrozenInstanceError):
            self.f.note = 1
        self.assertFalse(hasattr(self.f, "__dict__"))

    # --- bornes de la note
    def test_notes_limites_valides(self):
        Film("A", "B", 2000, 0)
        Film("A", "B", 2000, 10)

    def test_notes_hors_bornes(self):
        for n in (-0.1, 10.1, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                Film("A", "B", 2000, n)

    # --- types invalides / valeurs nulles
    def test_none(self):
        for args in [(None, "B", 2000, 5), ("A", None, 2000, 5),
                     ("A", "B", None, 5), ("A", "B", 2000, None)]:
            with self.assertRaises(TypeError):
                Film(*args)

    def test_types_invalides(self):
        for args in [(1, "B", 2000, 5), ("A", "B", "2000", 5),
                     ("A", "B", 2000.5, 5), ("A", "B", 2000, "9"),
                     ("A", "B", True, 5), ("A", "B", 2000, True)]:
            with self.assertRaises(TypeError):
                Film(*args)

    def test_chaines_vides(self):
        with self.assertRaises(ValueError):
            Film("", "B", 2000, 5)
        with self.assertRaises(ValueError):
            Film("A", "   ", 2000, 5)

    # --- JSON
    def test_aller_retour(self):
        self.assertEqual(Film.from_json(self.f.to_json()), self.f)

    def test_from_json_invalide(self):
        with self.assertRaises(json.JSONDecodeError):
            Film.from_json("{oups")
        with self.assertRaises(TypeError):
            Film.from_json('{"titre": "A"}')
        with self.assertRaises(ValueError):
            Film.from_json("[1, 2]")
        with self.assertRaises(TypeError):
            Film.from_json(None)
        with self.assertRaises(ValueError):
            Film.from_json('{"titre":"A","realisateur":"B","annee":2000,"note":50}')

    # --- tri
    def test_tri_par_note(self):
        a, b = Film("A", "x", 2000, 9), Film("B", "y", 1990, 3)
        self.assertEqual(sorted([a, b]), [b, a])
        self.assertEqual(max([a, b]), a)

    # --- favoris
    def test_favoris(self):
        liste = [self.f, Film("Dune", "Denis Villeneuve", 2021, 8)]
        self.assertEqual(favoris_from_json(favoris_to_json(liste)), liste)
        self.assertEqual(favoris_from_json("[]"), [])
        with self.assertRaises(ValueError):
            favoris_from_json('{"a": 1}')


if __name__ == "__main__":
    unittest.main()
