import random
chosen_number= random.randint(1,100)
attempts= 10

print("Guess a number between 1 and 100")
while(attempts > 0):
    print(f"You have {attempts} attempts")
    num= int(input("Guess a number: "))

    if num == chosen_number:
        print("You won.")
        break
    elif num > chosen_number:
        attempts -= 1
        print("Your guess is too high")
    elif num < chosen_number:
        attempts -= 1
        print("Your guess is too low")

print(f"You have {attempts} attempts left.")