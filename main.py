
import random

# Game choices
choices = {
    "s": 1,
    "w": -1,
    "g": 0
}

reverse_choices = {
    1: "Snake",
    -1: "Water",
    0: "Gun"
}

# Winning combinations (You, Computer)
winning_combinations = [
    (1, -1),
    (-1, 0),
    (0, 1)
]

print("=" * 35)
print("       SNAKE WATER GUN GAME")
print("=" * 35)

while True:

    # Get user choice
    youstr = input("\nChoose Snake (s), Water (w), or Gun (g): ").lower().strip()

    # Validate input
    if youstr not in choices:
        print("Invalid choice! Please enter s, w, or g.")
        continue

    you = choices[youstr]

    # Computer choice
    computer = random.choice(list(reverse_choices.keys()))

    # Display choices
    print("\nYou chose:", reverse_choices[you])
    print("Computer chose:", reverse_choices[computer])

    # Determine winner
    if you == computer:
        print("\nResult: It's a Draw!")

    elif (you, computer) in winning_combinations:
        print("\nResult: You Won! 🎉")

    else:
        print("\nResult: You Lost!")

    # Play again
    play_again = input("\nDo you want to play again? (y/n): ").lower().strip()

    if play_again != "y":
        print("\nThanks for playing! Goodbye.")
        break

print("=" * 35)
