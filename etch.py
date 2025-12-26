'''Etch a sketch'''

import turtle

t = turtle.Turtle()
screen = turtle.Screen()

def move_forward():
    t.forward(90)
    
def move_backwards():
    t.backwards(90)
    
def turn_left():
    new_heading = t.heading() + 10
    t.setheading(new_heading)

def turn_right():
   new_heading = t.heading() - 10
   t.setheading(new_heading)

def clear():
    t.clear()
    t.penup()
    t.home()
    t.pendown()
    

screen.listen()
screen.onkey(key="w", fun=move_forward)
screen.onkey(key="s", fun=move_backwards)
screen.onkey(key="a", fun=turn_left)
screen.onkey(key="d", fun=turn_right)
screen.onkey(key="c", fun=clear)
screen.exitonclick()
