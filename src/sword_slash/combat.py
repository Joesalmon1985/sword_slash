"""Combat logic — pure functions with injectable RNG."""

from __future__ import annotations

import random
from typing import Literal

from sword_slash.models import CombatResult, Enemy, Player, RNG, Sword, TurnResult

Action = Literal["stab", "slash", "special"]


def default_rng(low: int, high: int) -> int:
    """Return a random integer in [low, high] inclusive."""
    return random.randint(low, high)


def roll_damage(low: int, high: int, rng: RNG = default_rng) -> int:
    """Roll damage within the given inclusive range."""
    return rng(low, high)


def stab_damage(rng: RNG = default_rng) -> int:
    """Reliable low-to-medium damage."""
    return roll_damage(8, 12, rng)


def slash_damage(rng: RNG = default_rng) -> int:
    """Stronger, more variable damage."""
    return roll_damage(10, 20, rng)


def special_damage(sword: Sword, rng: RNG = default_rng) -> tuple[int, int, int, str]:
    """
    Return (damage, healing, enemy_attack_modifier, message) for a sword special.

    Fire: high damage. Nature: moderate damage + heal. Water: moderate damage + weaken.
    """
    if sword.id == "fire":
        damage = roll_damage(18, 25, rng)
        return damage, 0, 0, f"Flame Burst engulfs the foe for {damage} damage!"
    if sword.id == "nature":
        damage = roll_damage(12, 16, rng)
        healing = roll_damage(5, 8, rng)
        return (
            damage,
            healing,
            0,
            f"Vine Guard lashes out for {damage} damage and restores {healing} health.",
        )
    if sword.id == "water":
        damage = roll_damage(12, 16, rng)
        weaken = -3
        return (
            damage,
            0,
            weaken,
            f"Tidal Strike crashes for {damage} damage and weakens the enemy's next attack.",
        )
    raise ValueError(f"Unknown sword: {sword.id}")


def resolve_player_action(
    action: Action,
    player: Player,
    enemy: Enemy,
    rng: RNG = default_rng,
) -> CombatResult:
    """Apply a player combat action and return the result without mutating state."""
    sword = player.sword
    if action == "stab":
        damage = stab_damage(rng)
        return CombatResult(
            damage_dealt=damage,
            message=f"You stab {enemy.name} for {damage} damage.",
        )
    if action == "slash":
        damage = slash_damage(rng)
        return CombatResult(
            damage_dealt=damage,
            message=f"You slash {enemy.name} for {damage} damage.",
        )
    if action == "special":
        if sword is None:
            raise ValueError("Player has no sword equipped.")
        damage, healing, modifier, message = special_damage(sword, rng)
        return CombatResult(
            damage_dealt=damage,
            healing=healing,
            enemy_attack_modifier=modifier,
            message=message,
        )
    raise ValueError(f"Unknown action: {action}")


def apply_player_action(player: Player, enemy: Enemy, result: CombatResult) -> None:
    """Mutate player and enemy state from a combat result."""
    enemy.health = max(0, enemy.health - result.damage_dealt)
    if result.healing:
        player.heal(result.healing)
    if result.enemy_attack_modifier:
        enemy.attack_modifier += result.enemy_attack_modifier


def enemy_attack_damage(enemy: Enemy, rng: RNG = default_rng) -> int:
    """Roll enemy attack damage."""
    return roll_damage(enemy.attack_min, enemy.attack_max, rng)


def resolve_turn(
    action: Action,
    player: Player,
    enemy: Enemy,
    rng: RNG = default_rng,
    enemy_rng: RNG | None = None,
) -> TurnResult:
    """Resolve a full combat turn: player acts, then enemy if still alive."""
    attack_rng = enemy_rng or rng
    messages: list[str] = []
    player_result = resolve_player_action(action, player, enemy, rng)
    apply_player_action(player, enemy, player_result)
    messages.append(player_result.message)

    enemy_defeated = enemy.health <= 0
    enemy_damage = 0

    if not enemy_defeated:
        enemy_damage = enemy_attack_damage(enemy, attack_rng)
        player.health = max(0, player.health - enemy_damage)
        messages.append(f"{enemy.name} strikes you for {enemy_damage} damage.")
        enemy.attack_modifier = 0

    return TurnResult(
        player_action=player_result,
        enemy_damage=enemy_damage,
        player_defeated=player.health <= 0,
        enemy_defeated=enemy_defeated,
        messages=messages,
    )
