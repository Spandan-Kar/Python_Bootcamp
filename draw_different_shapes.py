import turtle
import random
colours= ["Red","Blue","Green","Pink","Yellow","Orange","Yellow","Brown","DarkOrchid","Wheat","SeaGreen"]

spandan= turtle.Turtle()

num_sides= 5

def draw_shape(num_sides):
    angle = 360 / num_sides
    for _ in range(5):

        spandan.forward(100)
        spandan.right(angle)

for shape_side_n in range(3,11):
    spandan.color(random.choice(colours))
    draw_shape(shape_side_n)

screen= turtle.Screen()
screen.exitonclick()