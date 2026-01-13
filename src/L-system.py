import turtle
from bourgeon import*
from fractal import*
from plante_aleatoire_fini import*
import sys
current_limit = sys.getrecursionlimit()
print(f"Limite actuelle de récursion : {current_limit}")

new_limit = 4000
sys.setrecursionlimit(new_limit)
print(f"Nouvelle limite de récursion définie à : {new_limit}")

turtle.hideturtle()
turtle.setup(1300,900)
turtle.bgcolor("#C7EBF7")

   
def action():
    print("cliqué")
    button.clear()
    lancer(1)
    lancccer(1)
    lanccer(1)
    
def is_clicked(x, y):
    return (x >= -50 and x <= 50) and (y >= 30 and y <= 80)

def clicked(x,y):
    return (x >= -450 and x <= -250) and (y >= 350 and y <= 500)

def click(x, y):
    if is_clicked(x, y):
        action()
    elif clicked(x,y):
        print("ça marche")
        window.clear()
        boutton()

        

window = turtle.Screen()


#création du bouton "lancer"
button = turtle.Turtle()

button.hideturtle()
button.speed(0)
button.color("pink")
button.penup()
button.goto(-50, 30)
button.pendown()
button.begin_fill()
for _ in range(2):
    button.forward(100)
    button.left(90)
    button.forward(50)
    button.left(90)
button.color("black")
button.up()
button.goto(0,45)
button.down()
button.write("LANCER", align="center", font=("Imprint MT Shadow", 14, "normal"))
button.color("pink")
button.end_fill()



#création du sol
floor = turtle.Turtle()

floor.hideturtle()
floor.speed(0)
floor.penup()
floor.color("#669E72")
floor.goto(-700,-200)
floor.begin_fill()
for _ in range(4):
    floor.forward(1400)
    floor.right(90)
floor.end_fill()


# Associer la fonction de clic à la fenêtre Turtle
window.onclick(click)

# Boucle principale de Turtle
turtle.mainloop()
