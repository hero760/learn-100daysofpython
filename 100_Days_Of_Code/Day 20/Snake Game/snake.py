from turtle import Turtle, Screen

STARTING_POSITIONS = [(0, 0), (-20, 0), (-40, 0)]
MOVE_DISTANCE = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0

class Snake:
    # Controls all the snake segment objects
    SCREEN = Screen()

    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]

    # Turtle set up for starting the game
    def create_snake(self):
        for position in STARTING_POSITIONS:
            new_snake_segment = Turtle(shape="square")
            new_snake_segment.color("white")
            new_snake_segment.penup()
            new_snake_segment.goto(position)
            self.segments.append(new_snake_segment)

    def move(self):
        for segment_number in range(len(self.segments) - 1, 0, -1):
            new_x_axis = self.segments[segment_number - 1].xcor()
            new_y_axis = self.segments[segment_number - 1].ycor()
            self.segments[segment_number].goto(new_x_axis, new_y_axis)
        (self.head.forward(MOVE_DISTANCE))

    def up(self):
        if self.head.heading() == DOWN:
            pass
        else:
            self.head.setheading(UP)

    def down(self):
        if self.head.heading() == UP:
            pass
        else:
            self.head.setheading(DOWN)

    def left(self):
        if self.head.heading() == RIGHT:
            pass
        else:
            self.head.setheading(LEFT)

    def right(self):
        if self.head.heading() == LEFT:
            pass
        else:
            self.head.setheading(RIGHT)

    # def create_snake_segment(current_all_snake_segments):
    #     # Creates new turtle (snake segment)
    #     new_turtle = Turtle(shape="square")
    #     new_turtle.color("white")
    #     new_turtle.penup()
    #     # Defines all the new segments of the snake
    #     if len(current_all_snake_segments) > 0:
    #         snake_length = len(current_all_snake_segments)
    #         last_snake_segment = current_all_snake_segments[snake_length - 1]
    #         current_heading_of_tail_end = last_snake_segment.heading()
    #         # Sets the heading and position of the new snake segment
    #         current_x_axis = last_snake_segment.xcor()
    #         current_y_axis = last_snake_segment.ycor()
    #         if current_heading_of_tail_end == 0:
    #             new_turtle.setheading(0)
    #             new_turtle.setposition(current_x_axis - 20, current_y_axis)
    #         elif current_heading_of_tail_end == 90:
    #             new_turtle.setheading(90)
    #             new_turtle.setposition(current_x_axis, current_y_axis - 20)
    #         elif current_heading_of_tail_end == 180:
    #             new_turtle.setheading(180)
    #             new_turtle.setposition(current_x_axis + 20, current_y_axis)
    #         elif current_heading_of_tail_end == 270:
    #             new_turtle.setheading(270)
    #             new_turtle.setposition(current_x_axis, current_y_axis + 20)
    #     # Define the new snake shape by returning it back to the main program
    #     new_all_turtles = current_all_snake_segments.append(new_turtle)
    #     return new_all_turtles
