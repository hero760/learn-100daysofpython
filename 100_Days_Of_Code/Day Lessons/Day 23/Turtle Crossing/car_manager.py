from turtle import Turtle
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 11


class CarManager(Turtle):
    def __init__(self, current_level):
        super().__init__()
        self.level = current_level
        self.penup()
        self.shape("square")
        self.shapesize(1, 2)
        self.setheading(180)
        self.color(random.choice(COLORS))
        self.goto(300, random.randint(-250, 250))

    def move(self):
        movement = STARTING_MOVE_DISTANCE + (self.level - 1) * MOVE_INCREMENT
        self.forward(movement)

    def next_level(self):
        self.level += 1
