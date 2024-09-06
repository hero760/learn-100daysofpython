from turtle import Turtle, Screen
import random
colors = ["black", "dodger blue", "olive drab", "dark orange", "dark red", "blue violet", "medium purple",
          "dark slate blue"]


def pick_direction():
    choice = random.choice([1, 2, 3])
    if choice == 1:
        timmy_the_turtle.right(90)
    elif choice == 2:
        timmy_the_turtle.right(180)
    elif choice == 3:
        timmy_the_turtle.left(90)


timmy_the_turtle = Turtle()
timmy_the_turtle.shape("turtle")
timmy_the_turtle.color("light sea green")
timmy_the_turtle.speed(3)
timmy_the_turtle.width(10)
for sides in range(1, 101):
    timmy_the_turtle.color(random.choice(colors))
    pick_direction()
    timmy_the_turtle.forward(25)


screen = Screen()
screen.exitonclick()
