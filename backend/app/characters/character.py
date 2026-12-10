from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.game_models import GameState


class Character(ABC):
    def __init__(self, name: str, health: int, luck: int, strength: int) -> None:
        self.name = name
        self.health = health
        self.luck = luck
        self.strength = strength
        self.ability_used = False

    @abstractmethod
    def use_ability(self, ctx: dict) -> dict:
        """Esegue l'abilità speciale della classe una volta per partita."""


class Mage(Character):
    def __init__(self) -> None:
        super().__init__(name="Mage", health=4, luck=2, strength=0)

    def use_ability(self, ctx: dict) -> dict:
        # Il Mago ha un bonus passivo permanente di +2 (luck) su ogni tiro evento
        return {"ability": "arcane_luck", "passive_roll_bonus": self.luck}


class Knight(Character):
    def __init__(self) -> None:
        super().__init__(name="Knight", health=6, luck=0, strength=3)

    def use_ability(self, ctx: dict) -> dict:
        # Il Cavaliere ha +3 di forza (strength) sommata al danno contro il boss
        return {"ability": "heavy_strike", "passive_boss_damage_bonus": self.strength}


class Archer(Character):
    def __init__(self) -> None:
        super().__init__(name="Archer", health=5, luck=0, strength=1)

    def use_ability(self, ctx: dict) -> dict:
        if self.ability_used:
            raise ValueError("Archer special ability already used in this game.")
        correct_index: int = ctx["correct_index"]
        options_count: int = ctx.get("options_count", 4)
        wrong_indices = [i for i in range(options_count) if i != correct_index]
        if not wrong_indices:
            raise ValueError("No wrong option available to remove.")
        self.ability_used = True
        return {"ability": "precision_shot", "removed_option_index": wrong_indices[0]}


class Thief(Character):
    def __init__(self) -> None:
        super().__init__(name="Thief", health=4, luck=0, strength=0)

    def use_ability(self, ctx: dict) -> dict:
        if self.ability_used:
            raise ValueError("Thief special ability already used in this game.")
        self.ability_used = True
        return {"ability": "shadow_step", "event_skipped": True}


class CharacterFactory(ABC):
    @abstractmethod
    def create_character(self) -> Character:
        """Factory method per creare un personaggio concreto."""


class MageFactory(CharacterFactory):
    def create_character(self) -> Mage:
        return Mage()


class KnightFactory(CharacterFactory):
    def create_character(self) -> Knight:
        return Knight()


class ArcherFactory(CharacterFactory):
    def create_character(self) -> Archer:
        return Archer()


class ThiefFactory(CharacterFactory):
    def create_character(self) -> Thief:
        return Thief()


class GameSetup:
    def __init__(self) -> None:
        self._factories: dict[str, CharacterFactory] = {
            "mage": MageFactory(),
            "knight": KnightFactory(),
            "archer": ArcherFactory(),
            "thief": ThiefFactory(),
        }

    def new_character(self, class_name: str) -> Character:
        key = class_name.strip().lower()
        if key not in self._factories:
            raise ValueError(f"Unknown character class: {class_name}")
        return self._factories[key].create_character()