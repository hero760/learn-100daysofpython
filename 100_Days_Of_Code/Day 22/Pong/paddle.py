from turtle import Turtle
MOVEMENT = 20
UP = 90
DOWN = 270


class Paddle(Turtle):

    def __init__(self):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.penup()
        self.resizemode("user")
        self.shapesize(stretch_wid=1, stretch_len=5)
        self.setheading(UP)

    def up(self):
        self.setheading(UP)
        self.forward(MOVEMENT)

    def down(self):
        self.setheading(DOWN)
        self.forward(MOVEMENT)

