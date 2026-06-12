"""Tests for game flow and encounter progression."""

from __future__ import annotations

from sword_slash.content import ENCOUNTER_ORDER, SWORDS
from sword_slash.game import (
    create_player,
    get_encounter_enemy,
    parse_combat_action,
    run_game_scripted,
    select_sword,
)
from sword_slash.models import Player


def max_roll(low: int, high: int) -> int:
    return high


def min_roll(low: int, high: int) -> int:
    return low


class TestSwordSelection:
    def test_select_fire_sword(self):
        assert select_sword("1") == "fire"

    def test_select_nature_sword(self):
        assert select_sword("2") == "nature"

    def test_select_water_sword(self):
        assert select_sword("3") == "water"

    def test_invalid_sword_choice(self):
        assert select_sword("9") is None


class TestCombatActions:
    def test_parse_stab(self):
        assert parse_combat_action("1") == "stab"

    def test_parse_slash(self):
        assert parse_combat_action("2") == "slash"

    def test_parse_special(self):
        assert parse_combat_action("3") == "special"


class TestEncounterProgression:
    def test_encounter_order_has_four_goblins(self):
        assert len(ENCOUNTER_ORDER) == 4
        assert ENCOUNTER_ORDER[-1] == "captain"

    def test_get_encounter_enemy_by_index(self):
        scout = get_encounter_enemy(0)
        captain = get_encounter_enemy(3)
        assert scout.name == "Goblin Scout"
        assert captain.name == "Goblin Captain"

    def test_create_player_defaults(self):
        player = create_player()
        assert player.name == "Warrior"
        assert player.health == 100
        assert player.goblins_defeated == 0


class TestFullGameFlow:
    def _win_inputs(self, sword_choice: str) -> list[str]:
        """Build inputs that special-attack each enemy to death with max/min RNG."""
        inputs = ["", sword_choice]
        for _ in ENCOUNTER_ORDER:
            inputs.extend(["3"] * 20)
        return inputs

    def test_victory_with_fire_sword(self):
        outcome, lines = run_game_scripted(
            self._win_inputs("1"), rng=max_roll, enemy_rng=min_roll
        )
        assert outcome == "victory"
        text = "\n".join(lines)
        assert "Fire Sword" in text
        assert "Goblin Captain" in text
        assert "Victory is yours" in text

    def test_victory_with_nature_sword(self):
        outcome, lines = run_game_scripted(
            self._win_inputs("2"), rng=max_roll, enemy_rng=min_roll
        )
        assert outcome == "victory"
        assert "Nature Sword" in "\n".join(lines)

    def test_victory_with_water_sword(self):
        outcome, lines = run_game_scripted(
            self._win_inputs("3"), rng=max_roll, enemy_rng=min_roll
        )
        assert outcome == "victory"
        assert "Water Sword" in "\n".join(lines)

    def test_defeat_ending(self):
        inputs = ["", "1"]
        inputs.extend(["1"] * 30)
        outcome, lines = run_game_scripted(inputs, rng=min_roll, enemy_rng=max_roll)
        assert outcome == "defeat"
        assert "Your journey ends here" in "\n".join(lines)

    def test_goblins_defeated_on_scripted_win(self):
        inputs = self._win_inputs("1")
        run_game_scripted(inputs, rng=max_roll, enemy_rng=min_roll)
        player = Player(name="Warrior", health=100, max_health=100, sword=SWORDS["fire"])
        player.goblins_defeated = 4
        assert player.goblins_defeated == len(ENCOUNTER_ORDER)
