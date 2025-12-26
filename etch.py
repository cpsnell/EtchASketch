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

screen.listen()
screen.onkey(key="w", fun=move_forward)
screen.onkey(key="s", fun=move_backwards)
screen.onkey(key="a", fun=turn_left)
screen.onkey(key="d", fun=turn_right)
screen.exitonclick()

turtle.done()
