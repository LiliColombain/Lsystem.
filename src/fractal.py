
from turtle import*
from turtle import Turtle
from implementation_pile import*



liste =  "F"
angle = 30
distance = 100



def regle_croissance(liste):
    if liste == "":
        return ""
    elif liste[0] == "F":
        return "S[E[-F][+F]]" + regle_croissance(liste[1:])
    else:
        return liste[0] + regle_croissance(liste[1:])
    
       
       
for i in range(7):
    liste = regle_croissance(liste)
    
    

def application(liste, angle, distance):
    penup()
    goto(370,-190)
    pendown()
    t = 25
    n = len(liste)
    setheading(90)
    P = Pile()
    speed(0)
    
    for i in range(n):
        
        if liste[i] == "F" or liste[i] == "S":
            pencolor("#58D090" if liste[i] == "F" else "#9B560C")
            pensize(t)
            forward(distance)
            distance = (distance /5)*4
        elif liste[i] == "E":
            t = (t*3)/5
            pensize(t)
        elif liste[i] == "+":
            left(angle)
        elif liste[i] == "-":
            right(angle)
        elif liste[i] == "[":
            P.empiler((pos(), heading(), distance, t))
        elif liste[i] == "]":
            s, a, d , e= P.depiler()
            goto(s)
            setheading(a)
            distance = d
            t = e
            pensize(e)
            pencolor("#9B560C")


def lanccer(generation):
    for i in range(generation):
        application(liste,angle,distance)
        regle_croissance(liste)
        
    
        
    
            
            
    
            