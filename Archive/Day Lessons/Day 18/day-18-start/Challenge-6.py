import turtle
from turtle import Turtle, Screen
import random

turtle.colormode(255)


def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return r, g, b


heading = 0
timmy_the_turtle = Turtle()
timmy_the_turtle.shape("turtle")
timmy_the_turtle.color("light sea green")
timmy_the_turtle.speed(0)
# timmy_the_turtle.width(10)
for sides in range(1, 101):
    timmy_the_turtle.color(random_color())
    timmy_the_turtle.circle(150)
    heading += 5
    timmy_the_turtle.setheading(heading)


screen = Screen()
screen.exitonclick()
