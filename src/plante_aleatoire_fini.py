from turtle import*
from random import randint
from implementation_pile import*



liste =  "B"



def regle_croissance(liste):
    if liste == "":
        return ""
    elif liste[0] == "B":
        n = randint(1, 100)
        if n < 50:
            return "F[[-B][+B]]F[+FB]-B" + "-f{[-f+f+f][+f-f-f]}" + regle_croissance(liste[1:])
        else:
            return "F[-B]F[-FB]+B" + "+f{[-f+f+f][+f-f-f]}" + regle_croissance(liste[1:])
    elif liste[0] == "F":
        return "FF" + regle_croissance(liste[1:])
    else:
        return liste[0] + regle_croissance(liste[1:])



for i in range(4):
    liste = regle_croissance(liste)



distance = 10
angle = 20
feuille = 6



def application(liste, angle, distance):
    hideturtle()
    n = len(liste)
    setheading(90)
    up()
    goto(-100,-200)
    down()
    P = Pile()
    speed(0)
    
    for i in range(n):
        down()
        if liste[i] == "F":
            pencolor("green")
            forward(distance)
        if liste[i] == "f":
            pencolor("#990D64")
            forward(feuille)
        elif liste[i] == "B":
            pass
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
        elif liste[i] == "{":
            color("#D8A3F0")
            begin_fill()
            
        elif liste[i] == "}":
            end_fill()
          
          
def lancccer(generation):
    for i in range(generation):
        application(liste,angle,distance)
        regle_croissance(liste)