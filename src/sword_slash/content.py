"""Story text, swords, enemies, and encounter data."""

from __future__ import annotations

from sword_slash.models import EnemyTemplate, Sword

SWORDS: dict[str, Sword] = {
    "fire": Sword(
        id="fire",
        name="Fire Sword",
        element="fire",
        special_name="Flame Burst",
        description="A blade wreathed in embers. Its special move deals devastating flame damage.",
    ),
    "nature": Sword(
        id="nature",
        name="Nature Sword",
        element="nature",
        special_name="Vine Guard",
        description="A living blade of woven vines. Its special move strikes and mends your wounds.",
    ),
    "water": Sword(
        id="water",
        name="Water Sword",
        element="water",
        special_name="Tidal Strike",
        description="A sword of flowing tide. Its special move surges forward and weakens the foe.",
    ),
}

ENEMIES: dict[str, EnemyTemplate] = {
    "scout": EnemyTemplate(
        id="scout",
        name="Goblin Scout",
        max_health=30,
        attack_min=4,
        attack_max=8,
        description="A wiry goblin with a rusted dagger, eyes gleaming from the brush.",
    ),
    "spearman": EnemyTemplate(
        id="spearman",
        name="Goblin Spearman",
        max_health=40,
        attack_min=6,
        attack_max=11,
        description="A goblin soldier thrusting a chipped spear with practiced aggression.",
    ),
    "brute": EnemyTemplate(
        id="brute",
        name="Goblin Brute",
        max_health=55,
        attack_min=8,
        attack_max=14,
        description="A hulking goblin swinging a crude club that cracks stone.",
    ),
    "captain": EnemyTemplate(
        id="captain",
        name="Goblin Captain",
        max_health=80,
        attack_min=10,
        attack_max=18,
        description="The scarred war-leader of the valley goblins, armor clanking with every step.",
    ),
}

ENCOUNTER_ORDER: list[str] = ["scout", "spearman", "brute", "captain"]

TITLE_SCREEN = """
╔══════════════════════════════════════╗
║            S W O R D   S L A S H     ║
║     Escape the Goblin-Infested Valley║
╚══════════════════════════════════════╝
"""

STORY_INTRO = """
You are a warrior fleeing through a narrow valley choked with fog and goblin war-drums.
Three elemental swords rest upon a mossy altar — your only hope of cutting a path to freedom.
Choose wisely. The goblins are already closing in.
"""

ENCOUNTER_TRANSITIONS: dict[str, str] = {
    "scout": (
        "You slip between twisted pines. A Goblin Scout drops from a branch, dagger raised!"
    ),
    "spearman": (
        "Deeper in the valley, a Goblin Spearman blocks the trail, spear leveled at your chest."
    ),
    "brute": (
        "The path narrows beside a ravine. A Goblin Brute lumbers forward, club dragging sparks."
    ),
    "captain": (
        "At the valley's end, the Goblin Captain steps from his war-tent. "
        "This is the final stand."
    ),
}

VICTORY_ENDING = """
The Goblin Captain falls. War-drums fall silent.
You sheath your sword and walk free of the valley, dawn breaking over distant hills.
Victory is yours, warrior.
"""

DEFEAT_ENDING = """
Darkness takes the edges of your vision. The goblins' laughter echoes as you fall.
The valley claims another soul. Your journey ends here.
"""

SWORD_CHOICE_PROMPT = """
Choose your sword:
  1) Fire Sword   — special: Flame Burst (high damage)
  2) Nature Sword — special: Vine Guard (damage + slight heal)
  3) Water Sword  — special: Tidal Strike (damage + weakens enemy)
"""

COMBAT_MENU = """
Combat options:
  1) Stab    — reliable, steady damage
  2) Slash   — stronger, more variable damage
  3) Special — use your sword's elemental power
"""
