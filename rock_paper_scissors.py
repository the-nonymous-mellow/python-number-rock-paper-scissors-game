import random

user_wins = 0
computer_wins = 0

options = ["rock", "paper", "scissors"]
options[0]

while True:
    user_input = input("Type Rock/Paper/Scissros or Q to quit: ").lower()
    if user_input == "q":
        break

    if user_input not in options:
        continue

    random_number = random.randint(0, 2)
    # rock: 0, paper: 1,scissors: 2

    computer_quess = options[random_number]
    print("Computer guessed", computer_quess + "." )

    if user_input == "rock" and computer_quess == "scissors":
        print("You win!")
        user_wins += 1

    elif user_input == "paper" and computer_quess == "rock":
        print("You win!")
        user_wins += 1

    elif user_input == "scissors" and computer_quess == "paper":
        print("You win!")
        user_wins += 1

    else:
        print("Computer wins")
        computer_wins += 1

    # ANOTHER WAY OF DOING IT

    # if user_input == "rock" and computer_quess == "scissors":
    #     print("You won!")
    #     user_wins += 1
    #     continue
    # if user_input == "paper" and computer_quess == "rock":
    #     print("You won!")
    #     user_wins += 1
    #     continue
    # if user_input == "scissors" and computer_quess == "paper":
    #     print("You won!")
    #     user_wins += 1
    #     continue

print("You won", user_wins, "times.")
print("Computer won", computer_wins, "times")
print("GoodBye!")    
