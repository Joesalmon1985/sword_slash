"""CLI entry point for Sword Slash."""

from __future__ import annotations

import sys

from sword_slash.game import run_game


def main() -> None:
    """Start the interactive terminal game."""
    outcome = run_game(input_fn=input, output_fn=print)
    sys.exit(0 if outcome == "victory" else 1)


if __name__ == "__main__":
    main()
