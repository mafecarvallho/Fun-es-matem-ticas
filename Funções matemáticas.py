import turtle 
from turtle import *

from time import sleep

t= Turtle()
t.speed(0)

# funções matemáticas

def raiz_quadrada(x):
    return x ** 0.5

def um_sobre_x(x):
    return x ** (-1)

def dois_elevado_x(x):
    return 2 ** x

def cinco_menos_x_elavado_dois(x):
    return 5 - x ** 2

def x_elevado_dois_menos_cinco_x_mais_seis(x):
    return x ** 2 - 5 * x + 6

def x_cubo_menos_x_quadrado_menos_x_mais_um(x):
 return x ** 3 - x ** 2 - x + 1 
 
# função do plano cartesiano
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
  
#bloco princpal


# raiz quadrada de x 
plano()
t.color('red')
t.pu()
t.goto(1 ,raiz_quadrada(1))
t.pd()
for x in range(2, 200):
    t.goto(x ,raiz_quadrada(x))
sleep(3)
t.clear()

# um sobre x (positivo)
plano()
t.color('red')
#grafico positivo
t.pu()
t.goto(1 ,um_sobre_x(1))
t.pd()
for x in range(2, 200):
    t.goto(x ,um_sobre_x(x))
sleep(3)
t.clear()

# dois elevado a x
plano()
t.color('red')
t.pu()
t.goto(-200 ,dois_elevado_x(-200))
t.pd()
for x in range(-100, 100):
    t.goto(x ,dois_elevado_x(x))
sleep(3)
t.clear()

#cinco menos x elevado a dois
plano()
t.color('red')
t.pu()
t.goto(-200 ,cinco_menos_x_elavado_dois(200))
t.pd()
for x in range(-100, 100):
    t.goto(x ,cinco_menos_x_elavado_dois(x))
sleep(3)
t.clear()

# x elevado dois menos cinco x mais seis
plano()
t.color('red')
t.pu()
t.goto(-200 ,x_elevado_dois_menos_cinco_x_mais_seis(-200))
t.pd()
for x in range(-100, 100):
    t.goto(x ,x_elevado_dois_menos_cinco_x_mais_seis(x))
sleep(3)
t.clear()

# x_cubo_menos_x_quadrado_menos_x_mais_um
plano()
t.color('red')
t.pu()
t.goto(-200 ,x_cubo_menos_x_quadrado_menos_x_mais_um(-200))
t.pd()
for x in range(-100, 100):
    t.goto(x ,x_cubo_menos_x_quadrado_menos_x_mais_um(x))
sleep(3)
t.clear()





mainloop()