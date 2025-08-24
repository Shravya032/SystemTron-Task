import turtle
import time
from datetime import datetime

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Analog Clock")
screen.setup(width=600, height=600)
screen.tracer(0)

clock = turtle.Turtle()
clock.hideturtle()
clock.pensize(3)
clock.color("white")

def draw_clock_face():
    clock.penup()
    clock.goto(0, -250)
    clock.pendown()
    clock.circle(250)
    
    clock.penup()
    for i in range(12):
        clock.goto(0, 0)
        clock.setheading(90 - i * 30)
        clock.forward(220)
        clock.pendown()
        clock.forward(20)
        clock.penup()

second_hand = turtle.Turtle()
minute_hand = turtle.Turtle()
hour_hand = turtle.Turtle()
for hand in (second_hand, minute_hand, hour_hand):
    hand.hideturtle()
    hand.pensize(2)
    hand.speed(0)
    hand.color("red" if hand == second_hand else "white")
def draw_hand(hand, angle, length):
    hand.clear()
    hand.penup()
    hand.goto(0, 0)
    hand.setheading(90)
    hand.right(angle)
    hand.pendown()
    hand.forward(length)
draw_clock_face()
while True:
    now = datetime.now()
    second = now.second
    minute = now.minute
    hour = now.hour % 12
    draw_hand(second_hand, second * 6, 180)
    draw_hand(minute_hand, minute * 6 + second * 0.1, 150)
    draw_hand(hour_hand, hour * 30 + minute * 0.5, 100)
    screen.update()
    time.sleep(1)
