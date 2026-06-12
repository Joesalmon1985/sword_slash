"""Core data models for Sword Slash."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable


@dataclass(frozen=True)
class Sword:
    """An elemental sword the player may wield."""

    id: str
    name: str
    element: str
    special_name: str
    description: str


@dataclass(frozen=True)
class EnemyTemplate:
    """Static enemy definition used to spawn encounters."""

    id: str
    name: str
    max_health: int
    attack_min: int
    attack_max: int
    description: str


@dataclass
class Enemy:
    """A living enemy in combat."""

    template: EnemyTemplate
    health: int
    attack_modifier: int = 0

    @property
    def name(self) -> str:
        return self.template.name

    @property
    def max_health(self) -> int:
        return self.template.max_health

    @property
    def attack_min(self) -> int:
        return max(1, self.template.attack_min + self.attack_modifier)

    @property
    def attack_max(self) -> int:
        return max(self.attack_min, self.template.attack_max + self.attack_modifier)

    @classmethod
    def from_template(cls, template: EnemyTemplate) -> Enemy:
        return cls(template=template, health=template.max_health)


@dataclass
class Player:
    """The warrior fleeing through the goblin valley."""

    name: str
    health: int
    max_health: int
    sword: Sword | None = None
    goblins_defeated: int = 0
    encounter_number: int = 0

    def is_alive(self) -> bool:
        return self.health > 0

    def heal(self, amount: int) -> int:
        before = self.health
        self.health = min(self.max_health, self.health + amount)
        return self.health - before


@dataclass
class CombatResult:
    """Outcome of a single player action."""

    damage_dealt: int = 0
    healing: int = 0
    enemy_attack_modifier: int = 0
    message: str = ""


@dataclass
class TurnResult:
    """Outcome of a full combat turn (player + enemy)."""

    player_action: CombatResult
    enemy_damage: int = 0
    player_defeated: bool = False
    enemy_defeated: bool = False
    messages: list[str] = field(default_factory=list)


RNG = Callable[[int, int], int]
