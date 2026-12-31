from worldview.WPoint import *
from worldview.VPoint import *
from worldview.WorldView import *
import tkinter as tk

#L'objectiu és:
# 1-Crear un objecte WorldView que defineixi les coordenades de visualització del món
#   i de la pantalla.
# 2-Mostrar un rectangle per pantalla

tkobj=tk.Tk()
w=tk.Canvas(tkobj,width=700,height=700)
w.pack()
#Definim les dimensions de la finestra
vmin=VPoint(0,0)
vmax=VPoint(700,700)
#Definim les dimensions de la finestra del mon
wmin=WPoint(0,0)
wmax=WPoint(1000,1000)

#Creem l'objecte WorldView per poder fer-hi transformades
wv=WorldView(wmin,wmax,vmin,vmax)

#Definim un rect. (50,50) a (200,200)
prect1=WPoint(50,50)
prect2=WPoint(950,950)

#Transformem els 2 punts del rectangle de món a pantalla per tal de visualitzar-lo
pv1=wv.worldToView(prect1)
pv2=wv.worldToView(prect2)
#El visualitzem
w.create_rectangle(pv1.x,pv1.y,pv2.x,pv2.y)

w.mainloop()