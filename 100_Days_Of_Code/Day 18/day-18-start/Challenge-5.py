import turtle
from turtle import Turtle, Screen
import random

turtle.colormode(255)


def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return r, g, b

directions = [0, 90, 180, 270]
timmy_the_turtle = Turtle()
timmy_the_turtle.shape("turtle")
timmy_the_turtle.color("light sea green")
timmy_the_turtle.speed(3)
timmy_the_turtle.width(10)
for sides in range(1, 101):
    timmy_the_turtle.color(random_color())
    timmy_the_turtle.setheading(random.choice(directions))
    timmy_the_turtle.forward(25)


screen = Screen()
screen.exitonclick()
