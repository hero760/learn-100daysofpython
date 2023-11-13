from turtle import Turtle, Screen
import random

timmy_the_turtle = Turtle()
timmy_the_turtle.shape("turtle")
timmy_the_turtle.color("light sea green")
timmy_the_turtle.pencolor()
for sides in range(3, 10):
    # r = random.randint()
    # b = random.randint()
    angle = 360 / sides
    for side in range(0, sides):
        timmy_the_turtle.forward(100)
        timmy_the_turtle.right(angle)

screen = Screen()
screen.exitonclick()
