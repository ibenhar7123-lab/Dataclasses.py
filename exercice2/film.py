from dataclasses import dataclass, asdict
import json


@dataclass(frozen=True, slots=True)
class Film:
    titre: str
    realisateur: str
    annee: int
    note: float

    def __post_init__(self):
        # Validation (frozen : on ne peut que contrôler, pas modifier)
        for nom in ("titre", "realisateur"):
            valeur = getattr(self, nom)
            if not isinstance(valeur, str):
                raise TypeError(f"{nom} doit être une chaîne.")
            if not valeur.strip():
                raise ValueError(f"{nom} ne peut pas être vide.")
        if isinstance(self.annee, bool) or not isinstance(self.annee, int):
            raise TypeError("annee doit être un entier.")
        if isinstance(self.note, bool) or not isinstance(self.note, (int, float)):
            raise TypeError("note doit être un nombre.")
        if self.note != self.note or not 0 <= self.note <= 10:  # NaN ou hors bornes
            raise ValueError("note doit être comprise entre 0 et 10.")

    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False)

    def est_classique(self):
        return self.annee < 2000

    @classmethod
    def from_json(cls, chaine):
        if not isinstance(chaine, str):
            raise TypeError("from_json attend une chaîne.")
        data = json.loads(chaine)
        if not isinstance(data, dict):
            raise ValueError("Le JSON doit représenter un objet.")
        return cls(**data)

    def __lt__(self, autre):
        """Ordre naturel : note croissante."""
        if not isinstance(autre, Film):
            return NotImplemented
        return self.note < autre.note


def favoris_to_json(films):
    return json.dumps([asdict(f) for f in films], ensure_ascii=False)


def favoris_from_json(chaine):
    data = json.loads(chaine)
    if not isinstance(data, list):
        raise ValueError("Le JSON doit être une liste.")
    return [Film(**d) for d in data]
