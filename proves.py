##provem coses

from worldview.WPoint import *
from worldview.VPoint import *
from worldview.WorldView import *
import tkinter as tk
from Camp import *
from Entitat import *
from math import pi, cos, sin
import json
import keyboard 
from random import random
import time

f=open("parametres.json", "r", encoding="utf-8")
params = json.load(f)


#Definim les dimensions de la finestra del mon
wmin=WPoint(0,0)
wmax=WPoint(145,85)


#Definim les dimensions de la finestra amb bona relacio amb les del campo
vmin=VPoint(0,0)
vmax=VPoint(10*wmax.x,10*wmax.y)

tkobj=tk.Tk()
w=tk.Canvas(tkobj,width=vmax.x,height=vmax.y)
w.pack()

wv=WorldView(wmin,wmax,vmin,vmax)

camp = Camp(params["camp"])

jugadors_1 = [Jugador_1(30,40, color = params["equips"]["equip1"]["color"])]
entitat = Jugador_2(80,30, vx=1, vy=2, color = params["equips"]["equip2"]["color"])
porter1 = Porter()


while True:

    w.delete("all")
    
    camp.pinta(w,wv)

    #creem els jugadors

    
    jugadors_1[0].pinta(w,wv)

    
    porter1.pinta(w,wv)

    entitat.mou(0.1)
    entitat.pinta(w, wv)

    w.update()
    time.sleep(0.1)
