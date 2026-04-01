from turtle import *
from random import randint
from time import sleep
t = Turtle()


# um sobre x 
def plano(): 
    t.color('black')
    #Y
    t.penup()
    t.goto(0, -300)
    t.pendown()
    t.goto(0, 300)
    t.left(90)
    t.stamp()
    # eixo X
    t.penup()
    t.goto(-300, 0)
    t.pendown()
    t.goto(300, 0)
    t.right(90)
    t.stamp()
    
def um_sobre_x(x):
    return (1/x)

  
plano()
t.color('red')
t.pu()
t.goto(1 ,um_sobre_x(1))
t.pd()
for x in range(2, 300):
    t.goto(x ,um_sobre_x(x))
sleep(3)
t.clear()

        



mainloop()