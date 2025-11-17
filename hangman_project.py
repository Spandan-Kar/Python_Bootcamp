import random

words_list= ["macbook","thinkpad","predator","alienware","inspiron","pavilion"]

chosen_word= random.choice(words_list)
print(chosen_word)

placeholder= ""
for i in range(1, len(chosen_word)):
    placeholder += "_"

print(placeholder)

game_over= False
correct_letters= []
lives= 4

while not game_over:

    guess= input("Guess a letter: ").lower()

    display= ""

    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letters.append(letter)
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"

    print(display)

    if "_" not in display:
        game_over= True
        print("You win.")

    if guess not in chosen_word:
        lives -= 1
        if(lives == 0):
            game_over= True
            print("You lose.")
