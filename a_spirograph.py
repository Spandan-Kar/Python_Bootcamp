import turtle
import random

spandan= turtle.Turtle()

colours= ["Red","Blue","Green","Pink","Yellow","Orange","Yellow","Brown","DarkOrchid","Wheat","SeaGreen"]
directions= [0,90,180,270]
# spandan.pensize(2)
spandan.speed("fastest")
turtle.colormode(255)

def random_colors():
    r= random.randint(0,255)
    g= random.randint(0,255)
    b= random.randint(0,255)
    random_color= (r,g,b)
    return random_color

def draw_spirograph(size_of_gap):
    for _ in range(int(360 / size_of_gap)):
        spandan.circle(100)
        spandan.color(random_colors())

        current_heading = spandan.heading()
        spandan.setheading(current_heading + 10)

draw_spirograph(10)

screen= turtle.Screen()
screen.exitonclick()