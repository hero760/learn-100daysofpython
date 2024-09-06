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
        self.setheading(random.choice(STARTING_HEADINGS))
        self.initial_heading = self.heading()
        self.goto(0, 0)
        self.width = 20
        self.current_heading = 0

    def move(self):
        self.forward(FORWARD)

    def wall_bounce(self):
        if 0 < self.heading() < 90:
            self.setheading(self.heading() - 90)
            self.current_heading = self.heading()
        elif 90 < self.heading() < 180:
            self.setheading(self.heading() + 90)
            self.current_heading = self.heading()
        elif 180 < self.heading() < 270:
            self.setheading(self.heading() - 90)
            self.current_heading = self.heading()
        elif 270 < self.heading():
            self.setheading(self.heading() + 90)
            self.current_heading = self.heading()

    def player_bounce(self):
        # if side == "left":
        if 0 < self.heading() < 90:
            self.setheading(self.heading() + 90)
            self.current_heading = self.heading()
        elif 90 < self.heading() < 180:
            self.setheading(self.heading() - 90)
            self.current_heading = self.heading()
        elif 180 < self.heading() < 270:
            self.setheading(self.heading() + 90)
            self.current_heading = self.heading()
        elif 270 < self.heading():
            self.setheading(self.heading() - 90)
            self.current_heading = self.heading()

    def next_round(self):
        if self.heading() <= 180:
            self.setheading(self.heading() + 180)
            self.goto(0, 0)
        else:
            self.setheading(self.heading() - 180)
            self.goto(0, 0)

