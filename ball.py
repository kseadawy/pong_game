import random
from turtle import Turtle

COLOR = "white"
class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.penup()
        self.color(COLOR)
        self.setpos(x=0, y=0)
        self.x_move = 10
        self.y_move = 10
        self.is_started = True

    def move(self):
        if self.is_started:
            x = self.xcor() + self.x_move
            y = self.ycor() + self.y_move
            self.setpos(x,y)

    def bounce_y(self):
        self.y_move*=-1

    def bounce_x(self):
        self.x_move*=-1

    def reset_position(self):
        self.setpos(0,0)
        self.is_started = False

    def start(self):
        self.is_started = True

    def pause(self):
        self.is_started = False