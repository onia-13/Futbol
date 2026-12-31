from worldview.WPoint import *
from worldview.VPoint import *
from worldview.WorldView import *
import tkinter as tk

class Camp:
    def __init__(self,xMin = 10,yMin=10,xMax=135,yMax=78):
        self.min = WPoint(xMin, yMin)
        self.max = WPoint(xMax,yMax) 

    def pinta(self, w, wv):
        vMin = wv.worldToView(self.min)
        vMax = wv.worldToView(self.max)
        w.create_rectangle(vMin.x,vMin.y,vMax.x,vMax.y,fill="#3DD675",)
        wbaix = WPoint((self.min.x + self.max.x)/2, self.min.y)
        wdalt = WPoint((self.min.x + self.max.x)/2, self.max.y)
        vbaix, vdalt = wv.worldToView(wbaix), wv.worldToView(wdalt)

        w.create_line(vbaix.x,vbaix.y,vdalt.x,vdalt.y)


