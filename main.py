import random

from Rock import Rock
from Scissors import Scissors
from Gamelogic import determine_winner
from Paper import Paper


def play_game():
    """Get the user's choice for the game."""
    print("\n=== Scissors, Paper, Rock ===")
    print("1. Scissors")
    print("2. Paper")
    print("3. Rock")

    weapons = {
        1: Scissors,
        2: Paper,
        3: Rock
    }

    while True:
        try:
            choice = int(input("\nEnter your choice (1-3): "))
            if choice not in weapons:
                raise ValueError
        except ValueError:
                print("Invalid input! Please enter a number between 1 and 3.")
                continue

        # Get user's choice
        user_choice = weapons[choice]()

        # Get computer's choice
        computer_choice = random.choice(list(weapons.values()))()

        # Display choices
        print(f"\nYou chose:", user_choice.name)
        print(f"Computer chose:", computer_choice.name)

        # Determine and display the winner
        winner = determine_winner(user_choice, computer_choice)

        print("\n" + "=" * 30)
        if winner == "tie":
            print("It's a tie!")
        elif winner == "user":
            print("🎉 You win!")
        else:
            print("💻 Computer wins!")
            print("=" * 30)

            break

def main():
    """Main program loop."""
    print("Welcome to Scissors, Paper, Rock!")
    print("You will play against the computer.")

    while True:
        play_game()

        # Ask if user wants to play again
        while True:
            play_again = input("\nDo you want to play again? (yes/no): ").lower()
            if play_again in ['yes', 'y', 'no', 'n']:
                break
            print("Please enter 'yes' or 'no'.")

        if play_again in ['no', 'n']:
            print("\nThanks for playing! Goodbye!")
            break


if __name__ == "__main__":
    main()
int(input("Enter your choice: "))