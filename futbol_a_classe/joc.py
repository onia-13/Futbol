import tkinter as tk
import time
import json
from Coche import *
from worldview.WPoint import *
from worldview.VPoint import *
from worldview.WorldView import *
import keyboard

#Aquesta classe fa anar el camp. S'ha creat ja que necessitarem afegir-li funcions com
#detectar si una pilota esta  a dins o fora del camp, etc.
class Campo:
    def __init__(self,x1,y1,x2,y2):
        self.pmin=WPoint(x1,y1)
        self.pmax=WPoint(x2,y2)
    def pinta(self,w,wv):
        p1=wv.worldToView(self.pmin)
        p2=wv.worldToView(self.pmax)
        w.create_rectangle(p1.x,p1.y,p2.x,p2.y)

#Como leer un fichero json
f=open("futbol_a_classe/futbol.json","r",encoding="utf-8")
params = json.load(f) #El resultado se guarda en un diccionario
print(params)
#print(params["camp"]["amplada"])

AMPLADA_PANTALLA=700
ALSADA_PANTALLA=600

wv=WorldView(WPoint(0,0),WPoint(1000/2,1200/2),VPoint(0,0),VPoint(AMPLADA_PANTALLA,ALSADA_PANTALLA))


tkobj=tk.Tk()
w=tk.Canvas(tkobj,width=AMPLADA_PANTALLA,height=ALSADA_PANTALLA)
w.pack()

campo=Campo(100,100,100+params["camp"]["amplada"],100+params["camp"]["alçada"])

c1=Coche(50,50,30,20)    #v=1
c2=Coche(50,150,30,20,2) #v=2
coches=[c1,c2] #creamos una lista de coches
while True: #Dividim el bucle infinit en 3 parts: moure els objectes, comprobar events del joc i pintar la pantalla
    #calcular los posibles movimientos
    for c in coches:    #AixĂ˛ s'haurĂ  de treure, ja que no mourem cotxes. Recorda que tot el que es pinti ha d'anar per WV
        c.mover()

    #Aquest tros de codi mostra l'exemple de com fer anar el teclat. En aquest cas, movem la window del mĂłn.
    #Ă‰s evident que aixĂ˛ no s'hauria d'implementar, ja que el teclat servirĂ  per a altres objectius.
    if keyboard.is_pressed("right arrow"):
        wv.translateWindow(10,0)
    if keyboard.is_pressed("left arrow"):
            wv.translateWindow(-10,0)
    if keyboard.is_pressed("up arrow"):
            wv.translateWindow(0,10)
    if keyboard.is_pressed("down arrow"):
            wv.translateWindow(0,-10)

    #Comprobaciones del juego: pelota sale del campo, entra en porterĂ­a, etc.
    #Colocar aquĂ­ el cĂłdigo necesario que detecte eventos: pelota fuera, pelota entra a gol, etc.
    
    #pintar pantalla
    w.delete("all") #borrar pantalla
    campo.pinta(w,wv)   #pintar campo
    for c in coches:
        c.pinta(w)

    w.update()
    time.sleep(0.05) #50/1000 = 50ms
