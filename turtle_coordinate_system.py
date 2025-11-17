import turtle
import random
import colorgram

is_race_on= False
screen= turtle.Screen()
colors= ["red","orange","yellow","green","blue","purple"]

screen.setup(height=500, width=500)
user_bet= screen.textinput(title="Make your bet", prompt= "Which turtle will win the race? Enter a color: ")
print(user_bet)
y_positions= [-70, -40, -10, 20, 50, 80]
all_spandan= []

for turtle_index in range(0,6):

    spandan= turtle.Turtle(shape="turtle")
    spandan.color(colors[turtle_index])
    spandan.penup()
    spandan.goto(x= -230, y= y_positions[turtle_index])
    all_spandan.append(spandan)

if user_bet:
    is_race_on= True

while is_race_on:

    for spand in all_spandan:
        if spand.xcor() > 230:
            is_race_on= False
            winning_color= spand.pencolor()
            if (winning_color == user_bet):
                print(f"You won! The {winning_color} turtle won.")
            else:
                print("You lost the game.")

        rand_distance = random.randint(0, 10)
        spand.forward(rand_distance)


screen.exitonclick()