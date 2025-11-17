# Higher order functions and event listeners

import turtle

spandan= turtle.Turtle()
screen= turtle.Screen()

def move_forwards():
    spandan.forward(20)


screen.listen() #Perform a function when a key is pressed
screen.onkey(key="space", fun=move_forwards)
screen.exitonclick()