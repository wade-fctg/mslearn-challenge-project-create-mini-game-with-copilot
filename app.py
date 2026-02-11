import random

# write 'hello world' to the console
print("Hello, welcome to Rock, Paper, Scissors!")

options = {
    "1": "Rock",
    "2": "Paper",
    "3": "Scissors"
}

# develop list of rules for the game. if user selects rock and computer selects scissors, user wins. if user selects paper and computer selects rock, user wins. if user selects scissors and computer selects paper, user wins. if both select the same option, it's a tie. otherwise, computer wins.


def assessor(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "It's a tie!"
    elif (user_choice == "1" and computer_choice == "3") or (user_choice == "2" and computer_choice == "1") or (user_choice == "3" and computer_choice == "2"):
        return "You win!"
    else:
        return "Computer wins!"


# create an exit variable to control the game loop
exit_game = False

# create a score variable to keep track of the user's score
score = 0
computer_score = 0

# create while look that continues until the user decides to exit
while not exit_game:

    # Display the options to the user
    print("Please choose an option:")
    for key, value in options.items():
        print(f"{key}: {value}")
    user_choice = input(
        "Enter the number corresponding to your choice (1, 2, 3 or q to exit): ")

    # Validate user input

    if user_choice.lower() == "q":
        print("Thanks for playing! Goodbye!")
        print(f"Your final score is: {score}")
        print(f"Computer's final score is: {computer_score}")
        # if computer score is higher than user score, print "Computer wins the game!" otherwise print "You win the game!"
        if computer_score > score:
            print("Computer wins the game!")
        elif score > computer_score:
            print("You win the game!")
        else:
            print("The game is a tie!")
        exit_game = True

    elif user_choice not in options:
        print("Invalid choice. Please enter 1, 2, or 3.")
        # restart the loop to ask for input again
        continue
    else:
        print(f"You selected {user_choice}.")

        # computer choice using random between 1 and 3.

        computer_choice = random.choice(list(options.keys()))

        print(f"Computer selected {computer_choice}.")
        # call the assessor function to determine the winner
        result = assessor(user_choice, computer_choice)
        print(result)
        # if the user wins, increment the score by 1
        if result == "You win!":
            score += 1

        elif result == "Computer wins!":
            computer_score += 1
            
        print(f"Your current score is: {score}")
        print(f"Computer's current score is: {computer_score}")
