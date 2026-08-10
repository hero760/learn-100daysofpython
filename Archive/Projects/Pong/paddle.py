from turtle import Turtle
UP = 90
DOWN = 270
FORWARD = 20


class Paddle(Turtle):

    def __init__(self, starting_position):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.speed("fastest")
        self.penup()
        self.goto(starting_position)
        self.shapesize(stretch_wid=1, stretch_len=5)
        self.setheading(UP)

    def move_up(self):
        self.setheading(UP)
        self.forward(FORWARD)

    def move_down(self):
        self.setheading(DOWN)
        self.forward(FORWARD)
        
    def paddle_detection(self, ball):
        # or ball.ycor()
        if self.xcor() - 10 <= ball.xcor() <= self.xcor() + 10 and self.ycor() - 40 <= ball.ycor() <= self.ycor() + 40:
            return True
