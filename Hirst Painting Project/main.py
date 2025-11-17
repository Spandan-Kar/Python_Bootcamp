import colorgram
import turtle
import random

# rgb_colors= []
# colors= colorgram.extract("image.jpg",30)
# # print(colors)
#
#
# for color in colors:
#     r= color.rgb.r
#     g= color.rgb.g
#     b= color.rgb.b
#     new_color= (r,g,b)
#     rgb_colors.append(new_color)
#
#print(rgb_colors)

colors_list= [(253, 251, 247), (253, 248, 252), (235, 252, 243), (198, 13, 32), (248, 236, 25), (40, 76, 188), (244, 247, 253), (39, 216, 69), (238, 227, 5), (227, 159, 49), (29, 40, 154), (212, 76, 15), (17, 153, 17), (241, 36, 161), (195, 16, 12), (223, 21, 120), (68, 10, 31), (61, 15, 8), (223, 141, 206), (11, 97, 62), (219, 159, 11), (54, 209, 229), (19, 21, 49), (238, 157, 216), (79, 74, 212), (10, 228, 238), (73, 212, 168), (93, 233, 198), (65, 231, 239), (217, 88, 51)]

spandan= turtle.Turtle()
turtle.colormode(255)
spandan.hideturtle()
spandan.penup()
spandan.setheading(225)
spandan.forward(325)
spandan.setheading(0)
number_of_dots= 100

spandan.speed("fastest")

for dot_count in range(1, number_of_dots + 1):
    spandan.dot(20, random.choice(colors_list))
    spandan.forward(50)

    if dot_count % 10 == 0:
        spandan.setheading(90)
        spandan.forward(50)
        spandan.setheading(180)
        spandan.forward(500)
        spandan.setheading(0)




screen= turtle.Screen()
screen.exitonclick()