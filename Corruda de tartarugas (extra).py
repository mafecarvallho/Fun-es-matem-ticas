
from turtle import *
from random import randint

# Corrida de Tartarugas

# funcao das tartarugas
def tartarugas(n):
    tartarugas_lista = []
    for x in range(n):
        t = Turtle()
        t.shape("turtle")
        t.pu()
        t.goto(-200 ,30 * x )
        t.pd()
        tartarugas_lista.append(t)
    return tartarugas_lista


lista_feita = tartarugas(5)

for num in range(30):
    for t in lista_feita:
        t.fd(randint(5,10))

mainloop()