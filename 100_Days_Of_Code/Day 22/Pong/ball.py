from turtle import Turtle
import random
FORWARD = 20
STARTING_HEADINGS = [45, 135, 225, 315]


class Ball(Turtle):

    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("blue")
        self.penup()
        self.setheading(random.choice(STARTING_HEADINGS))
        self.goto(0, 0)
        self.width = 20

    def move(self):
        self.forward(FORWARD)
