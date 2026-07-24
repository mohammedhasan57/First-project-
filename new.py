import random

choices = ["rock", "paper", "scissors"]

player = input("Enter rock, paper, or scissors: ").lower()
computer = random.choice(choices)

print("Computer:", computer)

if player == computer:
    print("It's a Tie!")
elif (player == "rock" and computer == "scissors") or \
     (player == "paper" and computer == "rock") or \
     (player == "scissors" and computer == "paper"):
    print("You Win!")
elif player in choices:
    print("Computer Wins!")
else:
    print("Invalid Input!")