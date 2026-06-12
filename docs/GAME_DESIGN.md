# Sword Slash — Game Design

## Overview

Sword Slash is a text-based CLI RPG. The player is a warrior escaping a goblin-infested valley, wielding one of three elemental swords through a linear sequence of encounters.

## Core Loop

1. Title screen and story intro
2. Choose an elemental sword
3. Fight four goblin encounters in order
4. Reach victory (defeat Goblin Captain) or defeat (health reaches zero)

## Swords

| Sword | Special Move | Effect |
|-------|-------------|--------|
| Fire Sword | Flame Burst | High damage (18–25) |
| Nature Sword | Vine Guard | Moderate damage (12–16) + heal (5–8) |
| Water Sword | Tidal Strike | Moderate damage (12–16) + weakens enemy next attack (−3) |

## Combat Actions

| Action | Damage | Notes |
|--------|--------|-------|
| Stab | 8–12 | Reliable, low-medium |
| Slash | 10–20 | Stronger, more variable |
| Special | Sword-dependent | Uses equipped sword power |

Each turn: player acts, then the enemy strikes if still alive.

## Enemies

| Enemy | HP | Attack | Role |
|-------|-----|--------|------|
| Goblin Scout | 30 | 4–8 | First encounter |
| Goblin Spearman | 40 | 6–11 | Second encounter |
| Goblin Brute | 55 | 8–14 | Third encounter |
| Goblin Captain | 80 | 10–18 | Final boss |

## Player Stats

- Name (default: Warrior)
- Health / Max Health (100)
- Chosen sword
- Goblins defeated
- Current encounter number

## Architecture

- `content.py` — story text, swords, enemies, encounter order (data only)
- `models.py` — dataclasses for Player, Enemy, Sword, etc.
- `combat.py` — pure combat functions with injectable RNG
- `game.py` — flow orchestration, I/O abstraction for testability
- `main.py` — CLI entry point

## Expansion Points

- Add swords in `content.SWORDS`
- Add enemies in `content.ENEMIES` and `ENCOUNTER_ORDER`
- Add story branches via new transition text and encounter routing in `game.py`
- New special moves in `combat.special_damage()`
