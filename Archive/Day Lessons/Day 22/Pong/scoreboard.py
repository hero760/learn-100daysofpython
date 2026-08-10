from turtle import Turtle
ALIGNMENT = "center"
FONT = ("consolas", 16, "normal")


class Scoreboard(Turtle):
    def __init__(self, setup_x_cord):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.color("white")
        self.speed("fastest")
        self.goto(setup_x_cord, 270)
        self.current_score = 0
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(f"Score: {self.current_score}", align=ALIGNMENT, move=False, font=FONT)

    def game_over(self):
        self.goto(0, 0)
        self.write(f"GAME OVER", align=ALIGNMENT, move=False, font=FONT)

    def add_score(self):
        self.current_score += 1
        self.update_scoreboard()
