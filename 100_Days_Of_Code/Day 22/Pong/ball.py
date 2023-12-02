from turtle import Turtle
FORWARD = 20


class Ball(Turtle):

    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("blue")
        self.penup()
        self.setheading(37)
        self.goto(0, 0)
        self.width = 20

    def move(self):
        self.forward(FORWARD)
