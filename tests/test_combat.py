"""Tests for combat mechanics."""

from __future__ import annotations

import pytest

from sword_slash.combat import (
    apply_player_action,
    enemy_attack_damage,
    resolve_player_action,
    resolve_turn,
    slash_damage,
    special_damage,
    stab_damage,
)
from sword_slash.content import ENEMIES, SWORDS
from sword_slash.models import Enemy, Player


def fixed_rng(value: int):
    """Return an RNG that always returns the given value."""

    def _rng(low: int, high: int) -> int:
        return value

    return _rng


def range_rng(low_val: int, high_val: int):
    """Return an RNG that alternates between low and high bounds."""

    calls = {"n": 0}

    def _rng(low: int, high: int) -> int:
        calls["n"] += 1
        return low_val if calls["n"] % 2 == 1 else high_val

    return _rng


class TestStabDamage:
    def test_stab_returns_value_in_range(self):
        assert stab_damage(fixed_rng(8)) == 8
        assert stab_damage(fixed_rng(12)) == 12

    def test_stab_via_resolve_player_action(self):
        player = Player(name="Test", health=100, max_health=100, sword=SWORDS["fire"])
        enemy = Enemy.from_template(ENEMIES["scout"])
        result = resolve_player_action("stab", player, enemy, fixed_rng(10))
        assert result.damage_dealt == 10
        assert "stab" in result.message.lower()


class TestSlashDamage:
    def test_slash_returns_value_in_range(self):
        assert slash_damage(fixed_rng(10)) == 10
        assert slash_damage(fixed_rng(20)) == 20

    def test_slash_via_resolve_player_action(self):
        player = Player(name="Test", health=100, max_health=100, sword=SWORDS["fire"])
        enemy = Enemy.from_template(ENEMIES["scout"])
        result = resolve_player_action("slash", player, enemy, fixed_rng(15))
        assert result.damage_dealt == 15


class TestSpecialMoves:
    def test_fire_flame_burst_high_damage(self):
        sword = SWORDS["fire"]
        damage, healing, modifier, message = special_damage(sword, fixed_rng(22))
        assert damage == 22
        assert healing == 0
        assert modifier == 0
        assert "Flame Burst" in message

    def test_nature_vine_guard_damage_and_heal(self):
        sword = SWORDS["nature"]
        rng = range_rng(14, 6)
        damage, healing, modifier, message = special_damage(sword, rng)
        assert damage == 14
        assert healing == 6
        assert modifier == 0
        assert "Vine Guard" in message

    def test_water_tidal_strike_damage_and_weaken(self):
        sword = SWORDS["water"]
        damage, healing, modifier, message = special_damage(sword, fixed_rng(14))
        assert damage == 14
        assert healing == 0
        assert modifier == -3
        assert "Tidal Strike" in message


class TestCombatResolution:
    def test_enemy_defeated(self):
        player = Player(name="Test", health=100, max_health=100, sword=SWORDS["fire"])
        enemy = Enemy.from_template(ENEMIES["scout"])
        enemy.health = 10

        turn = resolve_turn("stab", player, enemy, fixed_rng(10))
        assert turn.enemy_defeated is True
        assert turn.player_defeated is False
        assert enemy.health == 0

    def test_player_defeated(self):
        player = Player(name="Test", health=5, max_health=100, sword=SWORDS["fire"])
        enemy = Enemy.from_template(ENEMIES["brute"])
        calls = {"n": 0}

        def player_then_enemy_max(low: int, high: int) -> int:
            calls["n"] += 1
            if calls["n"] == 1:
                return low
            return high

        turn = resolve_turn("stab", player, enemy, player_then_enemy_max)
        assert turn.player_defeated is True
        assert turn.enemy_defeated is False
        assert player.health == 0

    def test_water_special_weakens_next_enemy_attack(self):
        player = Player(name="Test", health=100, max_health=100, sword=SWORDS["water"])
        enemy = Enemy.from_template(ENEMIES["brute"])
        enemy.health = 100

        resolve_turn("special", player, enemy, fixed_rng(14))
        assert enemy.attack_modifier == 0  # reset after enemy attacks

        enemy.attack_modifier = -3
        damage = enemy_attack_damage(enemy, fixed_rng(10))
        assert damage == 10
        assert enemy.attack_min == max(1, 8 - 3)

    def test_nature_special_heals_player(self):
        player = Player(name="Test", health=50, max_health=100, sword=SWORDS["nature"])
        enemy = Enemy.from_template(ENEMIES["scout"])
        enemy.health = 100

        result = resolve_player_action("special", player, enemy, range_rng(12, 7))
        apply_player_action(player, enemy, result)
        assert player.health == 57
        assert enemy.health == 88


class TestApplyPlayerAction:
    def test_damage_reduces_enemy_health(self):
        player = Player(name="Test", health=100, max_health=100, sword=SWORDS["fire"])
        enemy = Enemy.from_template(ENEMIES["scout"])
        result = resolve_player_action("stab", player, enemy, fixed_rng(10))
        apply_player_action(player, enemy, result)
        assert enemy.health == ENEMIES["scout"].max_health - 10
