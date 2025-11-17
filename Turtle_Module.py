import turtle

timmy_the_turtle= turtle.Turtle()

timmy_the_turtle.shape("turtle")
timmy_the_turtle.color("Red","Green")

for _ in range(4):
    timmy_the_turtle.forward(100)
    timmy_the_turtle.left(90)


screen= turtle.Screen()
screen.exitonclick()

import heros