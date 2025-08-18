import time
from turtle import Turtle, Screen

from ball import Ball
from paddle import Paddle
from playground import PlayGround
from scoreboard import ScoreBoard

def end():
    screen.bye()

screen = Screen()
screen.bgcolor("black")
screen.title("Pong")
screen.setup(width=800, height=600)
screen.tracer(0)

play_ground = PlayGround()
r_paddle = Paddle(x=350)
l_paddle = Paddle(x=-350)
ball_game = Ball()
play_ground.create_center_line()
score = ScoreBoard()


screen.onkeypress(fun=r_paddle.up, key="Up")
screen.onkeypress(fun=r_paddle.down, key="Down")
screen.onkeypress(fun=l_paddle.up, key="w")
screen.onkeypress(fun=l_paddle.down, key="s")
screen.onkeypress(fun=ball_game.start, key="Return")
screen.onkeypress(fun=ball_game.pause, key="p")
screen.onkeypress(fun=end, key="Escape")

screen.listen()


is_game_on = True
while is_game_on:
    time.sleep(0.1)

    ball_game.move()

    if ball_game.ycor() > 280 or ball_game.ycor() < -280:
        ball_game.bounce_y()
    if (ball_game.distance(r_paddle) < 50 and ball_game.xcor() > 340) or (ball_game.distance(l_paddle) < 50 and ball_game.xcor() < -340) :
        ball_game.bounce_x()
    if ball_game.xcor() > 360:
        score.update_score('r')
        ball_game.reset_position()
    if ball_game.xcor() < -360:
        score.update_score('l')
        ball_game.reset_position()

    screen.update()





screen.exitonclick()