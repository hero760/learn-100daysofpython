import random
import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

# Set the game variables
player = Player()
scoreboard = Scoreboard()
cars = []
screen = Screen()
level = 1

# Set up the game Screen
screen.setup(width=600, height=600)
screen.tracer(0)

# Set up movement keys
screen.listen()
screen.onkey(player.move_forward, "Up")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    # Detect player and car collision
    for car in cars:
        if car.xcor() + 10 > player.xcor() > car.xcor() - 10 and car.ycor() + 20 > player.ycor() > car.ycor() - 20:
            game_over = Scoreboard()
            game_over.game_over()
            game_is_on = False
    # Add new cars to the playing field
    if random.choice([True, False]):
        if random.choice([True, False]):
            cars.append(CarManager(level))

    # Move all the cars
    for car in cars:
        car.move()

    # Check if the player hit the finish line and start next round
    if player.finish_line():
        scoreboard.next_level()
        level += 1
        for car in cars:
            car.next_level()

    screen.update()
screen.exitonclick()
