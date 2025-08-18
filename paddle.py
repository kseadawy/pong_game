from http.cookiejar import cut_port_re
from turtle import Turtle

COLOR = "white"
UP = 20
DOWN = -20

class Paddle(Turtle):
    def __init__(self, x):
        super().__init__()
        self.shape("square")
        self.shapesize(stretch_len=0.5,stretch_wid=5)
        self.penup()
        self.color(COLOR)
        self.setpos(x=x,y=0)
        print(f"{self.screen.window_height()}")

    def move(self, distance):
        current_position = self.pos()
        new_position = (current_position[0], current_position[1] + distance)
        print(f"Paddle position: {new_position[1]}")
        print(f"Paddle width: {self.shapesize()[0]}")
        if (self.screen.window_height()/2)-(self.shapesize()[0]*10) < new_position[1] or (self.screen.window_height()/2*-1) + (self.shapesize()[0]*10) > new_position[1]:
            print(f"Screen height: {self.screen.window_height()}")
        else:
            self.setpos(new_position)

    def down(self):
        self.move(DOWN)

    def up(self):
        self.move(UP)

