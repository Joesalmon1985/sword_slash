"""Game flow: story, encounters, and win/lose logic."""

from __future__ import annotations

from typing import Callable, TextIO

from sword_slash.combat import Action, default_rng, resolve_turn
from sword_slash.content import (
    COMBAT_MENU,
    DEFEAT_ENDING,
    ENCOUNTER_ORDER,
    ENCOUNTER_TRANSITIONS,
    ENEMIES,
    STORY_INTRO,
    SWORD_CHOICE_PROMPT,
    SWORDS,
    TITLE_SCREEN,
    VICTORY_ENDING,
)
from sword_slash.models import Enemy, Player, RNG

InputFn = Callable[[], str]
OutputFn = Callable[[str], None]

SWORD_CHOICES = {"1": "fire", "2": "nature", "3": "water"}
ACTION_CHOICES = {"1": "stab", "2": "slash", "3": "special"}


def create_player(name: str = "Warrior", max_health: int = 100) -> Player:
    """Create a fresh player with default stats."""
    return Player(name=name, health=max_health, max_health=max_health)


def select_sword(choice: str) -> str | None:
    """Map a menu choice to a sword id, or None if invalid."""
    return SWORD_CHOICES.get(choice.strip())


def parse_combat_action(choice: str) -> Action | None:
    """Map a menu choice to a combat action, or None if invalid."""
    return ACTION_CHOICES.get(choice.strip())  # type: ignore[return-value]


def get_encounter_enemy(encounter_index: int) -> Enemy:
    """Spawn the enemy for the given encounter index (0-based)."""
    enemy_id = ENCOUNTER_ORDER[encounter_index]
    return Enemy.from_template(ENEMIES[enemy_id])


def run_combat(
    player: Player,
    enemy: Enemy,
    input_fn: InputFn,
    output_fn: OutputFn,
    rng: RNG = default_rng,
    enemy_rng: RNG | None = None,
) -> bool:
    """
    Run combat until the player or enemy is defeated.

    Returns True if the player wins, False if defeated.
    """
    output_fn(f"\n--- Combat: {enemy.name} ({enemy.health}/{enemy.max_health} HP) ---")
    output_fn(enemy.template.description)

    while player.is_alive() and enemy.health > 0:
        output_fn(COMBAT_MENU)
        output_fn(f"Your health: {player.health}/{player.max_health}")

        choice = input_fn().strip()
        action = parse_combat_action(choice)
        if action is None:
            output_fn("Invalid choice. Enter 1, 2, or 3.")
            continue

        turn = resolve_turn(action, player, enemy, rng, enemy_rng)
        for message in turn.messages:
            output_fn(message)
        output_fn(f"{enemy.name}: {max(0, enemy.health)}/{enemy.max_health} HP")

        if turn.player_defeated:
            return False
        if turn.enemy_defeated:
            return True

    return player.is_alive()


def run_encounter(
    player: Player,
    encounter_index: int,
    input_fn: InputFn,
    output_fn: OutputFn,
    rng: RNG = default_rng,
    enemy_rng: RNG | None = None,
) -> bool:
    """
    Run a single encounter including transition text and combat.

    Returns True if the player survives, False if defeated.
    """
    enemy_id = ENCOUNTER_ORDER[encounter_index]
    player.encounter_number = encounter_index + 1
    output_fn(ENCOUNTER_TRANSITIONS[enemy_id])

    enemy = get_encounter_enemy(encounter_index)
    won = run_combat(player, enemy, input_fn, output_fn, rng, enemy_rng)

    if won:
        player.goblins_defeated += 1
        output_fn(f"You defeated {enemy.name}!\n")
    return won


def run_game(
    input_fn: InputFn,
    output_fn: OutputFn,
    rng: RNG = default_rng,
    enemy_rng: RNG | None = None,
    player_name: str = "Warrior",
) -> str:
    """
    Run the full game from title screen to ending.

    Returns 'victory' or 'defeat'.
    """
    output_fn(TITLE_SCREEN)
    output_fn("Press Enter to begin your escape...")
    input_fn()

    output_fn(STORY_INTRO)
    player = create_player(name=player_name)

    output_fn(SWORD_CHOICE_PROMPT)
    while True:
        choice = input_fn().strip()
        sword_id = select_sword(choice)
        if sword_id is None:
            output_fn("Invalid choice. Enter 1, 2, or 3.")
            continue
        player.sword = SWORDS[sword_id]
        output_fn(f"You take the {player.sword.name}. {player.sword.description}\n")
        break

    for index in range(len(ENCOUNTER_ORDER)):
        if not run_encounter(player, index, input_fn, output_fn, rng, enemy_rng):
            output_fn(DEFEAT_ENDING)
            return "defeat"

    output_fn(VICTORY_ENDING)
    return "victory"


def run_game_scripted(
    inputs: list[str],
    output: TextIO | None = None,
    rng: RNG = default_rng,
    enemy_rng: RNG | None = None,
    player_name: str = "Warrior",
) -> tuple[str, list[str]]:
    """
    Run the game with a scripted list of inputs for testing.

    Returns (outcome, captured_output_lines).
    """
    lines: list[str] = []
    index = 0

    def input_fn() -> str:
        nonlocal index
        if index >= len(inputs):
            raise EOFError("Scripted inputs exhausted")
        value = inputs[index]
        index += 1
        return value

    def output_fn(text: str) -> None:
        lines.append(text)
        if output is not None:
            print(text, file=output)

    outcome = run_game(input_fn, output_fn, rng, enemy_rng, player_name)
    return outcome, lines
