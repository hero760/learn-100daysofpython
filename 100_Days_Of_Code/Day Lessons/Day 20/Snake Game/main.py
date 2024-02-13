from turtle import Screen
from snake import Snake
import time


# Creates new turtles (Snake Game segments) and adds all_turtles which is the main control of the turtles

# Set up the screen for the game
screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("My Snake Game Games")
screen.tracer(0)

snake = Snake()

screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")


game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move()

# The method for ending the game, simple mouse click on the screen
screen.exitonclick()
