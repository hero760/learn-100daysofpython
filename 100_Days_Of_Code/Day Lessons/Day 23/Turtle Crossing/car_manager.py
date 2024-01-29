from turtle import Turtle
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10


class CarManager(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.shape("square")
        self.level = 1
        self.shapesize(1, 2)
        self.setheading(180)

    def move(self):
        movement = STARTING_MOVE_DISTANCE + (self.level - 1) * MOVE_INCREMENT
        self.forward(movement)
        print(movement)

    def next_level(self):
        self.level += 1
