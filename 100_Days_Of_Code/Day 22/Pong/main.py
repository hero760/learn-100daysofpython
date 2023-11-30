from turtle import Screen
from paddle import Paddle
import time

# Set up the screen for the game board
screen = Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.title("Pong")
screen.tracer(0)

# Set up the paddles for the game players
right_paddle = Paddle()
right_paddle.goto(350, 0)
left_paddle = Paddle()
left_paddle.goto(-350, 0)

# Create the game inputs
screen.listen()
screen.onkey(right_paddle.up, "Up")
screen.onkey(right_paddle.down, "Down")
screen.onkey(left_paddle.up, "w")
screen.onkey(left_paddle.down, "s")

game_is_on = True
while game_is_on:
    screen.update()
    # time.sleep(0.1)

screen.exitonclick()
