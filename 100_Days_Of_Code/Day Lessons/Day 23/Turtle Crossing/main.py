import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

# Set the game variables
player = Player()
scoreboard = Scoreboard()
car_manager = CarManager()
screen = Screen()

# Set up the game Screen
screen.setup(width=600, height=600)
screen.tracer(0)

# Set up movement keys
screen.listen()
screen.onkey(player.move_forward, "Up")

game_is_on = True
while game_is_on:
    time.sleep(0.1)

    # Check if the player hit the finish line and start next round
    if player.finish_line():
        scoreboard.next_level()
        car_manager.next_level()
        car_manager.move()
    screen.update()
