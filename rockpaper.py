import random

def get_computer_choice():
    """Randomly select rock, paper, or scissors for the computer."""
    choices = ['rock', 'paper', 'scissors']
    return random.choice(choices)

def determine_winner(user_choice, computer_choice):
    """Determine the winner based on the game rules."""
    if user_choice == computer_choice:
        return "tie"
    elif (user_choice == 'rock' and computer_choice == 'scissors') or \
         (user_choice == 'scissors' and computer_choice == 'paper') or \
         (user_choice == 'paper' and computer_choice == 'rock'):
        return "user"
    else:
        return "computer"

def play_game():
    print("Welcome to Rock-Paper-Scissors Game ")
    print("Instructions: Type 'rock', 'paper', or 'scissors' to play.\n")

    user_score = 0
    computer_score = 0

    while True:
        user_choice = input("Enter your choice (rock/paper/scissors): ").lower()

        if user_choice not in ['rock', 'paper', 'scissors']:
            print("Invalid choice! Please try again.\n")
            continue

        computer_choice = get_computer_choice()
        print(f"\nYou chose: {user_choice}")
        print(f"Computer chose: {computer_choice}")

        result = determine_winner(user_choice, computer_choice)

        if result == "tie":
            print("It's a Tie!\n")
        elif result == "user":
            print("You Win!\n")
            user_score += 1
        else:
            print("You Lose!\n")
            computer_score += 1

        print(f"Scores: You = {user_score} | Computer = {computer_score}\n")

        play_again = input("Do you want to play another round? (yes/no): ").lower()
        if play_again != 'yes':
            print("\nThanks for playing! Final Score:")
            print(f"You: {user_score} | 💻 Computer: {computer_score}")
            if user_score > computer_score:
                print("Congratulations! You are the champion!")
            elif user_score < computer_score:
                print("Better luck next time!")
            else:
                print("It's a perfect tie!")
            break

play_game()
