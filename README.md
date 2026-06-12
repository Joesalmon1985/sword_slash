# Sword Slash

A text-based CLI RPG. Play as a warrior escaping a goblin-infested valley, choosing one of three elemental swords to fight your way to freedom.

## What It Is

You face four goblin encounters in sequence — Scout, Spearman, Brute, and the Goblin Captain boss. Each turn you **Stab**, **Slash**, or use your sword's **Special Move**:

- **Fire Sword** — Flame Burst (high damage)
- **Nature Sword** — Vine Guard (damage + slight heal)
- **Water Sword** — Tidal Strike (damage + weakens enemy next attack)

## Install & Run

Requires Python 3.10+.

```bash
# Clone and enter the project
git clone https://github.com/Joesalmon1985/sword_slash.git
cd sword_slash

# Run directly (no install required)
PYTHONPATH=src python3 -m sword_slash.main

# Or install in editable mode
pip install -e .
sword-slash
```

## Tests

```bash
pip install -e ".[dev]"
pytest
```

Tests cover combat mechanics (stab, slash, all three specials), enemy/player defeat, and full game flow (victory and defeat paths).

## Current Features

- Title screen and story intro
- Three elemental swords with unique special moves
- Four goblin encounters including Goblin Captain boss
- Turn-based combat (stab, slash, special)
- Victory and defeat endings
- Injectable RNG for deterministic testing
- Console entry point (`sword-slash`)

## Known Limitations

- No save/load — each run starts fresh
- Linear story with no branching choices beyond sword selection
- Single player class (Warrior) with fixed stats
- Text-only, no graphics or sound
- Enemy AI is a simple random attack each turn

## Suggested Next Milestones

1. **Player naming** — prompt for a custom warrior name at start
2. **Item pickups** — health potions between encounters
3. **Status effects** — burn (fire), regen (nature), soak (water) lasting multiple turns
4. **Story branches** — optional paths or side encounters in the valley
5. **Difficulty modes** — adjust enemy HP/damage or player health
6. **Richer boss fight** — Captain special abilities or multi-phase combat

## Project Layout

```
src/sword_slash/
  main.py      # CLI entry point
  game.py      # Game flow and I/O
  combat.py    # Combat logic (pure functions)
  models.py    # Dataclasses
  content.py   # Story and game data
tests/
docs/
  GAME_DESIGN.md
  SMOKE_TEST.md
```
