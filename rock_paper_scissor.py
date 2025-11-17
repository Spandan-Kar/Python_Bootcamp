import random
# Rock
rock= """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""

# Paper
paper= """
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""

# Scissors
scissor= """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""

#Now let's start coding the logic part of the game
choices= [rock,paper,scissor]
user= input("Enter your choice : rock, paper or scissor\n")



if user == "rock":
    print("You :")
    print(rock)
    computer = random.choice(choices)

    if computer == rock:
        print("Computer :")
        print(rock)
        print("It's a tie")

    elif computer == paper:
        print("Computer :")
        print(paper)
        print("Computer Won")

    elif computer == scissor:
        print("Computer :")
        print(scissor)
        print("You win")

elif user == "paper":
    print("You :")
    print(paper)
    computer = random.choice(choices)

    if computer == rock:
        print("Computer :")
        print(rock)
        print("You win")

    elif computer == paper:
        print("Computer :")
        print(paper)
        print("It's a tie")

    elif computer == scissor:
        print("Computer :")
        print(scissor)
        print("Computer Won")

elif user == "scissor":
    print("You :")
    print(scissor)
    computer = random.choice(choices)

    if computer == rock:
        print("Computer :")
        print(rock)
        print("Computer Won")

    elif computer == paper:
        print("Computer :")
        print(paper)
        print("You won")

    elif computer == scissor:
        print("Computer :")
        print(scissor)
        print("It's a tie")