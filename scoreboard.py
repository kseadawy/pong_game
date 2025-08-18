from turtle import Turtle

ALIGNMENT = "center"
FONT =  ("Courier", 24, "bold")
COLOR = "white"
class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.r_score = 0
        self.l_score = 0
        self.penup()
        self.color(COLOR)
        self.hideturtle()
        self.update_score()

    def update_score(self, player=None):
        if player is None:
            pass
        elif player.lower() == 'r':
            self.r_score+=1
        elif player.lower() == 'l':
            self.l_score+=1
        self.clear()
        self.setpos(0, 250)
        self.write(f"{self.l_score} : {self.r_score}", align=ALIGNMENT, font=FONT)