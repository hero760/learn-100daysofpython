from turtle import Turtle
import random
FORWARD = 20
STARTING_HEADINGS = [45, 135.0, 225, 315]
GAME_HEADINGS = [45, 135.0, 225, 315]


class Ball(Turtle):

    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("blue")
        self.penup()
        # self.setheading(STARTING_HEADINGS[2])
        self.setheading(random.choice(STARTING_HEADINGS))
        self.initial_heading = self.heading()
        self.goto(0, 0)
        self.width = 20

    def move(self):
        self.forward(FORWARD)

    def wall_bounce(self):
        if 0 < self.heading() < 90:
            self.setheading(self.heading() - 90)
        elif 90 < self.heading() < 180:
            self.setheading(self.heading() + 90)
        elif 180 < self.heading() < 270:
            self.setheading(self.heading() - 90)
        elif 270 < self.heading():
            self.setheading(self.heading() + 90)

    def player_bounce(self, side):
        if side == "left":
            if 0 < self.heading() < 90:
                self.setheading(self.heading() + 90)
            elif 90 < self.heading() < 180:
                self.setheading(self.heading() - 90)
            elif 180 < self.heading() < 270:
                self.setheading(self.heading() + 90)
            elif 270 < self.heading():
                self.setheading(self.heading() - 90)

        if side == "right":
            if 0 < self.heading() < 90:
                self.setheading(self.heading() - 90)
            elif 90 < self.heading() < 180:
                self.setheading(self.heading() + 90)
            elif 180 < self.heading() < 270:
                self.setheading(self.heading() - 90)
            elif 270 < self.heading():
                self.setheading(self.heading() + 90)
