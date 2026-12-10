import random
from typing import Optional


class DiceService:
    def __init__(self, seed: Optional[int] = None) -> None:
        self._rng = random.Random(seed)

    def roll_d20(self, bonus: int = 0) -> tuple[int, int]:
        """
        Tira un dado d20 e applica il bonus (es. Fortuna del Mago).
        Restituisce (tiro_grezzo, tiro_totale_limitato_tra_1_e_20).
        """
        raw = self._rng.randint(1, 20)
        total = max(1, min(20, raw + bonus))
        return raw, total

    def roll_damage(self, strength: int = 0) -> tuple[int, int]:
        """Calcola il danno al boss: d20 + Forza del personaggio."""
        raw = self._rng.randint(1, 20)
        return raw, raw + strength