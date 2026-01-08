import turtle
import time
import random

sc = turtle.Screen()
sc.title("Pong Game")
sc.bgcolor("white")
sc.setup(width=1000, height=600)
sc.tracer(0)

# variable set up
playerScore = 0
compScore = 0

left_pad = turtle.Turtle()
left_pad.speed(0)
left_pad.shape("square")
left_pad.color("black")
left_pad.shapesize(stretch_wid=6, stretch_len=2)
left_pad.penup()
left_pad.goto(-400, 0)

right_pad = turtle.Turtle()
right_pad.speed(0)
right_pad.shape("square")
right_pad.color("black")
right_pad.shapesize(stretch_wid=6, stretch_len=2)
right_pad.penup()
right_pad.goto(400, 0)

ball = turtle.Turtle()
ball.speed(0)
ball.shape("circle")
ball.color("black")
ball.shapesize(2, 2)
ball.penup()
ball.goto(0, 0)

ball.dx = random.choice([-8, 8])
ball.dy = random.choice([-8, 8])

score = turtle.Turtle()
score.speed(0)
score.penup()
score.hideturtle()
score.color("red")
score.goto(-380, 250)
score.write("Computer: 0", align="center", font=("Courier", 24, "normal"))
score.color("blue")
score.goto(380, 250)
score.write("Player: 0", align="center", font=("Courier", 24, "normal"))

# Functions
def update_score():
    score.clear()
    score.color("red")
    score.goto(-380, 250)
    score.write(f"Computer: {compScore}", align="center", font=("Courier", 24, "normal"))
    score.color("blue")
    score.goto(380, 250)
    score.write(f"Player: {playerScore}", align="center", font=("Courier", 24, "normal"))

def reset_ball(direction):
    ball.goto(0, 0)
    ball.dx = direction * random.choice([8, 10])
    ball.dy = random.choice([-8, 8])

def player_up():
    if right_pad.ycor() < 240:
        right_pad.sety(right_pad.ycor() + 20)

def player_down():
    if right_pad.ycor() > -240:
        right_pad.sety(right_pad.ycor() - 20)

def compUp():
    y = left_pad.ycor()
    if y < 260:
        y += 20
        left_pad.sety(y)

def compDown():
    y = left_pad.ycor()
    if y > -260:
        y -= 20
        left_pad.sety(y)

sc.listen()
sc.onkeypress(player_up, "z")
sc.onkeypress(player_down, "x")
sc.onkeypress(compUp, "v")

while True:
    sc.update()
    time.sleep(0.01)

    # Move ball
    ball.setx(ball.xcor() + ball.dx)
    ball.sety(ball.ycor() + ball.dy)

    # Wall collision
    if ball.ycor() >= 250 or ball.ycor() <= -250:
        ball.dy *= -1

    # Scoring
    if ball.xcor() >= 500:
        compScore += 1
        update_score()
        reset_ball(-1)

    if ball.xcor() <= -500:
        playerScore += 1
        update_score()
        reset_ball(1)

    # Paddle collision (right)
    if (360 < ball.xcor() < 380) and \
       (right_pad.ycor() - 60 < ball.ycor() < right_pad.ycor() + 60):
        ball.setx(360)
        ball.dx *= -1

    # Paddle collision (left)
    if (-380 < ball.xcor() < -360) and \
       (left_pad.ycor() - 60 < ball.ycor() < left_pad.ycor() + 60):
        ball.setx(-360)
        ball.dx *= -1

