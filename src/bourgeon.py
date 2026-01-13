from turtle import*
from random import randint
from implementation_pile import*


liste =  "B"
distance = 25
angle = 22.5


def regle_croissance(liste):
    if liste == "":
        return ""
    elif liste[0] == "B":
        return "F[[-B][+B]]F[+FB]-B" + regle_croissance(liste[1:])
    elif liste[0] == "F":
        return "FF" + regle_croissance(liste[1:])
    else:
        return liste[0] + regle_croissance(liste[1:])



for i in range(3):
    liste = regle_croissance(liste)



distance = 25
angle = 20



def application(liste, angle, distance):
    hideturtle()
    n = len(liste)
    setheading(90)
    up()
    goto(-400,-200)
    down()
    P = Pile()
    speed(0)
    
    for i in range(n):
        down()
        if liste[i] == "F":
            pencolor("green")
            forward(distance)
        elif liste[i] == "B":
            dot(15, "#0988AB") 
        elif liste[i] == "+":
            left(angle)
        elif liste[i] == "-":
            right(angle)
        elif liste[i] == "[":
            P.empiler((pos(), heading()))
        elif liste[i] == "]":
            s, a = P.depiler()
            up()
            goto(s)
            down()
            setheading(a)
            pencolor("blue")
            
            
def lancer(generation):
    for i in range(generation):
        application(liste,angle,distance)
        regle_croissance(liste)