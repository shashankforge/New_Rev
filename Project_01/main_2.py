"""Snake, Water, Gun game.

1 for Snake, -1 for Water, 0 for Gun.
"""

import random

CHOICE_MAP = {"s": 1, "w": -1, "g": 0}
NAME_MAP = {1: "Snake", -1: "Water", 0: "Gun"}
# Pairs of (player, computer) where player wins:
# Snake drinks Water, Water drowns Gun, Gun shoots Snake.
WINNING_PAIRS = {(1, -1), (-1, 0), (0, 1)}


def decide_outcome(player: int, computer: int) -> str:
    """Return the round outcome for player vs computer."""
    if player == computer:
        return "Tie!"
    if (player, computer) in WINNING_PAIRS:
        return "You win!"
    return "You lose!"


def play_round() -> None:
    """Prompt the user for a move, pick a random computer move, and print the result."""
    you_str = input("Enter your choice (s for Snake, w for Water, g for Gun): ").strip().lower()
    if you_str not in CHOICE_MAP:
        print("Invalid choice! Please enter 's', 'w', or 'g'.")
        return

    player = CHOICE_MAP[you_str]
    computer = random.choice([-1, 0, 1])

    print(f"You chose {NAME_MAP[player]}")
    print(f"Computer chose {NAME_MAP[computer]}")
    print(decide_outcome(player, computer))


if __name__ == "__main__":
    play_round()
