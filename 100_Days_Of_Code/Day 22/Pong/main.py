from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard
import time

# Set the Game Screen
screen = Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.title("Pong")
screen.tracer(0)

# Set Game Objects
right_paddle = Paddle((350, 0))
left_paddle = Paddle((-350, 0))
ball = Ball()
left_scoreboard = Scoreboard(-150)
right_scoreboard = Scoreboard(150)

# Listen for game inputs
screen.listen()
screen.onkey(right_paddle.move_up, "Up")
screen.onkey(right_paddle.move_down, "Down")
screen.onkey(left_paddle.move_up, "w")
screen.onkey(left_paddle.move_down, "s")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    ball.move()

    # Detection on either side of the screen
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.wall_bounce()

    # Detection with paddles
    if left_paddle.paddle_detection(ball) is True:
        ball.player_bounce()
    if right_paddle.paddle_detection(ball) is True:
        ball.player_bounce()

    # Detection of missing the paddles
    # Right Paddle
    if ball.xcor() > 380:
        left_scoreboard.current_score += 1
        left_scoreboard.update_scoreboard()
        ball.next_round()
    # Left Paddle
    if ball.xcor() < -380:
        right_scoreboard.current_score += 1
        right_scoreboard.update_scoreboard()
        ball.next_round()


screen.exitonclick()
