import turtle

spandan= turtle.Turtle()

for _ in range(15):
    spandan.forward(10)
    spandan.penup()
    spandan.forward(10)
    spandan.pendown()

screen= turtle.Screen()
screen.exitonclick()