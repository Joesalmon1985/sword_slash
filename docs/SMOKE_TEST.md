# Smoke Test — Sword Slash

Manual verification checklist for the vertical slice.

## Prerequisites

```bash
cd /path/to/sword_slash
pip install -e ".[dev]"   # optional, for pytest
```

## 1. Game Starts

```bash
python -m sword_slash.main
# or after install:
sword-slash
```

- [ ] Title screen displays "SWORD SLASH"
- [ ] Press Enter shows story intro
- [ ] Sword selection prompt appears

## 2. Each Sword Choice

Repeat the game three times, choosing a different sword each run.

### Fire Sword (choice 1)

- [ ] "Fire Sword" confirmation text appears
- [ ] Special move "Flame Burst" deals noticeably high damage in combat

### Nature Sword (choice 2)

- [ ] "Nature Sword" confirmation text appears
- [ ] Special move "Vine Guard" deals damage and restores some health

### Water Sword (choice 3)

- [ ] "Water Sword" confirmation text appears
- [ ] Special move "Tidal Strike" deals damage and reports weakening the enemy

## 3. Combat Actions

During any encounter, test each action at least once:

- [ ] **Stab (1)** — steady damage, message mentions stab
- [ ] **Slash (2)** — variable damage, message mentions slash
- [ ] **Special (3)** — sword-specific effect and message

## 4. Encounter Progression

Play through a full winning run:

- [ ] Goblin Scout encounter with transition text
- [ ] Goblin Spearman encounter with transition text
- [ ] Goblin Brute encounter with transition text
- [ ] Goblin Captain (final boss) encounter with transition text
- [ ] Victory ending displays after defeating the Captain

## 5. Defeat Path

Start a new game and deliberately lose (e.g., choose Nature Sword and only Stab until health reaches zero):

- [ ] Defeat ending displays ("Your journey ends here")

## 6. Goblin Captain Fight

- [ ] Captain has 80 HP (shown in combat status)
- [ ] Captain deals heavier damage than earlier goblins
- [ ] Defeating Captain triggers victory ending

## Automated Smoke Script

For a non-interactive quick check:

```bash
python3 -c "
from sword_slash.game import run_game_scripted
from tests.test_game_flow import max_roll, min_roll
outcome, _ = run_game_scripted(['', '1'] + ['1']*80, rng=max_roll, enemy_rng=min_roll)
print('Outcome:', outcome)
assert outcome == 'victory'
print('Smoke test passed')
"
```
