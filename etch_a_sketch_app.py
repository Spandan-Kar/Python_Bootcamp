import turtle
import colorgram

spandan = turtle.Turtle()
screen= turtle.Screen()

def move_forwards():
    spandan.forward(10)

def move_backwards():
    spandan.backward(10)

def turn_left():
    new_heading= spandan.heading() + 10
    spandan.setheading(new_heading)

def turn_right():
    new_heading = spandan.heading() - 10
    spandan.setheading(new_heading)

def clear():
    spandan.clear()
    spandan.penup()
    spandan.home()
    spandan.pendown()

screen.listen()
screen.onkey(move_forwards,"w")
screen.onkey(move_backwards,"s")
screen.onkey(turn_left,"a")
screen.onkey(turn_right,"d")
screen.onkey(clear,"c")
screen.exitonclick()