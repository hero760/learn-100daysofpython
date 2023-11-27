# import colorgram
#
# colors = colorgram.extract("image.jpg", 30)
# position = 0
# rgb_colors = []
#
# for color in colors:
#     position += 1
#     rgb = color.rgb
#     rgb_list = list(rgb)
#     rgb_tuple = tuple(rgb_list)
#     rgb_colors.append(rgb_tuple)

import turtle
import random

COLOR_LIST = [(198, 13, 32), (248, 236, 25), (40, 76, 188), (39, 216, 69), (238, 227, 5), (227, 159, 49),
              (29, 40, 154), (212, 76, 15), (17, 153, 17), (241, 36, 161), (195, 16, 12), (223, 21, 120),
              (68, 10, 31), (61, 15, 8), (223, 141, 206), (11, 97, 62), (219, 159, 11), (54, 209, 229), (19, 21, 49),
              (238, 157, 216), (79, 74, 212), (10, 228, 238), (73, 212, 168), (93, 233, 198), (65, 231, 239),
              (217, 88, 51)]
COLOR_LIST_SIZE = len(COLOR_LIST)

screen = turtle.Screen()
screen.colormode(255)

tim = turtle.Turtle()
tim.speed(0)
tim.shape("turtle")
tim.penup()
tim.hideturtle()
for y_axis in range(10):
    tim.goto(0, y_axis*50)
    for x_axis in range(10):
        random_number = random.randint(0, COLOR_LIST_SIZE - 1)
        color = COLOR_LIST[random_number]
        tim.pencolor(color)
        tim.dot(20)
        tim.forward(50)

screen.exitonclick()
