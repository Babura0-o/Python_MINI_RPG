# Python Mini RPG ⚔️

A small, turn-based terminal RPG written in Python. Fight a randomly attacking enemy using attacks, healing, and blocks.

## Features

- **Turn-based combat:** Choose an action on each turn.
- **Attack:** Deal a random 5–10 damage to the enemy.
- **Heal:** Restore a random 11–15 HP, with a limit of five heals per game.
- **Block:** Reduce incoming damage to one-third.
- **Enemy attack patterns:** The enemy can charge a stronger attack before using it.
- **Replay:** Start another battle after the current one ends.

## Requirements

- Python 3.8 or newer
- No third-party packages are required. The game uses Python's standard-library `random` module.

## Run locally

1. Clone the repository:

   ```bash
   git clone https://github.com/Babura0-o/Python_MINI_RPG.git
   ```

2. Move into the project directory:

   ```bash
   cd Python_MINI_RPG
   ```

3. Run the game:

   ```bash
   python main.py
   ```

   On some systems, use `python3 main.py` instead.

## How to play

At each turn, enter one of the available actions:

| Action | Effect |
| --- | --- |
| `Attack` | Deal 5–10 random damage to the enemy. |
| `Heal` | Restore 11–15 random HP. You have five heals per game. |
| `Block` | Reduce the next incoming attack's damage to one-third. |

Both the player and enemy start with 100 HP. The enemy normally deals 6–12 damage and can charge a heavier attack that deals 12–18 damage.

The game ends when either the player or enemy runs out of HP. You can then choose whether to play again.

## Project structure

```text
Python_MINI_RPG/
├── main.py       # Game loop and combat logic
├── README.md     # Project documentation
└── .gitignore    # Files Git should ignore
```

## What this project practices

- Variables and basic data types
- `while` loops and conditional statements
- User input and string handling
- Random number generation
- Basic game-state management

## Current limitations

This is an early command-line project. The game logic currently lives in one file, and there is no automated test suite, difficulty selection, save system, or graphical interface.

## Possible improvements

- Split combat actions into reusable functions.
- Add difficulty levels and multiple enemy types.
- Add input validation and clearer combat summaries.
- Introduce automated tests for the game logic.

## License

No license has been added yet. Until a license is chosen, the repository is publicly viewable, but reuse and redistribution are not automatically granted.
