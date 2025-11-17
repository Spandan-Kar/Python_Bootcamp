import turtle
import random

spandan= turtle.Turtle()

colours= ["Red","Blue","Green","Pink","Yellow","Orange","Yellow","Brown","DarkOrchid","Wheat","SeaGreen"]
directions= [0,90,180,270]
spandan.pensize(15)
spandan.speed("fastest")
turtle.colormode(255)

def random_colors():
    r= random.randint(0,255)
    g= random.randint(0,255)
    b= random.randint(0,255)
    random_color= (r,g,b)
    return random_color

for _ in range(200):
    spandan.color(random_colors())
    spandan.forward(30)
    spandan.setheading(random.choice(directions))



screen= turtle.Screen()
screen.exitonclick()