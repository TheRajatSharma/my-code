import random

def game():
    print("Welcome to Rock, Paper, Scissors Game")
    print("Choices:")
    print("r for Rock")
    print("p for Paper")
    print("s for Scissors")
    choices = ["r", "p", "s"]
    computer = random.choice(choices)

    user = input("Enter your choice (r/p/s): ").lower()

    if user not in choices:
        print("Invalid choice. Please choose r, p, or s.")
        return

    print(f"Computer chose: {computer}")

    if user == computer:
        print("It's a draw!")

    elif (user == "r" and computer == "s") or \
         (user == "s" and computer == "p") or \
         (user == "p" and computer == "r"):
        print("You win!")

    else:
        print("You lose!")

game()


