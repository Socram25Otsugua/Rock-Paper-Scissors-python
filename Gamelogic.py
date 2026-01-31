def determine_winner(user_choice, computer_choice):
    """Determine the winner of the game."""
    if type(user_choice) == type(computer_choice):
        return "tie"

    # Assuming each class has a beats() method
    if user_choice.beats(computer_choice):
        return "user"
    else:
        return "computer"
