from turtle import Turtle


class PlayGround:
    def __init__(self):
        self.border = Turtle()
        self.center_line = Turtle()
        self.create_border()
        self.create_center_line()


    def create_border(self):
        self.border.penup()
        self.border.color("white")
        self.border.hideturtle()
        self.border.setpos(-380,-280)
        self.border.setheading(270)
        self.border.pensize(10)
        self.border.pendown()
        for i in range(4):
            new_heading = self.border.heading() + 90
            self.border.setheading(new_heading)
            if i%2 == 0:
                self.border.forward(760)
            else:
                self.border.forward(570)

    def create_center_line(self):
        self.center_line.penup()
        self.center_line.color("white")
        self.center_line.hideturtle()
        self.center_line.setheading(90)
        self.center_line.setpos(x=0, y=-260)
        self.center_line.pensize(5)
        is_pen_down = True
        for i in range(26):
            if is_pen_down:
                is_pen_down = False
                self.center_line.pendown()
            else:
                is_pen_down = True
                self.center_line.penup()
            self.center_line.forward(20)



