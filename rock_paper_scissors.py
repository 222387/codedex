"""
Create a Rock Paper Scissors game where the player inputs their choice
and plays  against a computer that randomly selects its move, 
with the game showing who won each round.
Add a score counter that tracks player and computer wins, 
and allow the game to continue until the player types “quit”.
"""
import random

def get_player_choice():
    while True:
        choice = input("Enter your choice (r for rock, p for paper, s for scissors) or 'quit' to exit: ").lower()
        if choice in ["r", "p", "s", "quit"]:
            if choice == "r":
                return "rock"
            elif choice == "p":
                return "paper"
            elif choice == "s":
                return "scissors"
            else:
                return "quit"
        else:
            print("Invalid choice. Please try again.")

def get_computer_choice():
    return random.choice(["rock", "paper", "scissors"])

def determine_winner(player, computer):
    if player == computer:
        return "It's a tie!"
    elif (player == "rock" and computer == "scissors") or \
         (player == "paper" and computer == "rock") or \
         (player == "scissors" and computer == "paper"):
        return "You win!"
    else:
        return "Computer wins!"

def main():
    player_score = 0
    computer_score = 0

    print("Welcome to Rock Paper Scissors!")
    print("Type 'quit' at any time to exit the game.")

    while True:
        player_choice = get_player_choice()

        if player_choice == "quit":
            break

        computer_choice = get_computer_choice()

        print(f"You chose {player_choice}.")
        print(f"Computer chose {computer_choice}.")

        result = determine_winner(player_choice, computer_choice)
        print(result)

        if result == "You win!":
            player_score += 1
        elif result == "Computer wins!":
            computer_score += 1

        print(f"Score - You: {player_score}, Computer: {computer_score}")

    print("Thanks for playing!")

if __name__ == "__main__":
    main()