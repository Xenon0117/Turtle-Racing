from turtle import Turtle
FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    def __init__(self, shape = "classic", undobuffersize = 1000, visible = True):
        super().__init__(shape, undobuffersize, visible)
        self.color('white')
        self.hideturtle()
        self.penup()
        self.level = 1
        self.update_level()

    def update_level(self):
        self.clear()
        self.goto(-200, 250)
        self.write(arg=f"Level: {self.level}", move=False, align='center', font=FONT)

    def increase_score(self):
        self.level+=1
        self.update_level()

    def game_over(self):
        # self.clear()
        self.goto(x=0, y=0)
        self.write(arg=f"GAME OVER", move=False, align='center', font=FONT)
        return False