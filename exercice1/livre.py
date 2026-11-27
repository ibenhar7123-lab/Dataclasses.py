from dataclasses import dataclass, asdict, replace
import json


@dataclass(frozen=True, slots=True)
class Livre:
    titre: str
    auteur: str
    annee: int
    prix: float

    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False)

    # --- Extensions ---
    def promo(self, prix_reduit):
        """Retourne un NOUVEAU livre avec le prix modifié (l'original reste intact)."""
        return replace(self, prix=prix_reduit)

    @classmethod
    def from_json(cls, chaine):
        return cls(**json.loads(chaine))

    def __lt__(self, autre):
        """Ordre naturel : par prix croissant (utilisé par sorted / min / max)."""
        if not isinstance(autre, Livre):
            return NotImplemented
        return self.prix < autre.prix
