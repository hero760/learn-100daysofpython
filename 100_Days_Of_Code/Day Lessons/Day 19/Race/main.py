from turtle import Turtle, Screen
import random

is_race_on = False
screen = Screen()
screen.setup(500, 400)
user_bet = screen.textinput(title="Make your bet", prompt="Which turtle will win the race? Enter a color: ")
colors = ["red", "orange", "yellow", "green", "blue", "purple"]
all_turtles = []

for turtle_index in range(0, 6):
    new_turtle = Turtle(shape="turtle")
    new_turtle.penup()
    new_turtle.speed(0)
    new_turtle.color(colors[turtle_index])
    new_turtle.goto(x=-230, y=-100 + (turtle_index * 30))
    all_turtles.append(new_turtle)

if user_bet:
    is_race_on = True

while is_race_on:

    for turtle in all_turtles:
        rand_distance = random.randint(0, 10)
        turtle.forward(rand_distance)
        if turtle.xcor() > 250:
            is_race_on = False
            winner_color = list(turtle.color())
            winner_color = winner_color[0]
            if user_bet == winner_color:
                print(f"You guessed right! The winning turtle is {winner_color}.")
            else:
                print(f"You guessed incorrectly. The winning turtle is {winner_color}.")

screen.exitonclick()
