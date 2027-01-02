##provem coses

from worldview.WPoint import *
from worldview.VPoint import *
from worldview.WorldView import *
import tkinter as tk
from Camp import *
import Entitat
from math import pi, cos, sin
import json
import keyboard 
from random import random

f=open("parametres.json", "r", encoding="utf-8")
params = json.load(f)
print(params)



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
camp.pinta(w,wv)
w.mainloop()
