from worldview.WPoint import *
from worldview.VPoint import *
from worldview.WorldView import *
import tkinter as tk

class Camp:

    def __init__(self, params):
        Camp.params = params
        self.min = WPoint(params["punt_inicial"]["x"], params["punt_inicial"]["y"])
        self.max = WPoint(params["punt_inicial"]["x"] + params["amplada"], params["punt_inicial"]["y"] + params["alçada"])
        self.amplada = params["amplada"]
        self.alçada = params["alçada"]
        self.radi_centre = params["radi_centre"]
        self.area_gran = params["area_gran"]
        self.area_petita = params["area_petita"]
        self.porteria = params["porteria"]

    def pinta(self, w, wv):

        #Rectangle del camp (horitzontal)
        vMin = wv.worldToView(self.min)
        vMax = wv.worldToView(self.max)

        w.create_rectangle(vMin.x,vMin.y,vMax.x,vMax.y,fill="#3DD675",)

        #linia del mig
        wbaix = self.min + WPoint(self.amplada/2,0)
        wdalt = self.max - WPoint(self.amplada/2,0)
        vbaix, vdalt = wv.worldToView(wbaix), wv.worldToView(wdalt)

        w.create_line(vbaix.x,vbaix.y,vdalt.x,vdalt.y)

        #cercle centre
        wmig = WPoint((self.min.x + self.max.x)/2, (self.min.y + self.max.y)/2)
        p1 = wv.worldToView(wmig+WPoint(-self.radi_centre, self.radi_centre))
        p2 = wv.worldToView(wmig+WPoint(self.radi_centre, -self.radi_centre))

        w.create_oval(p1.x, p1.y, p2.x, p2.y)

        #grans
        p1 = wv.worldToView(self.min + WPoint(0,(self.alçada-self.area_gran["alçada"])/2))
        p2 = wv.worldToView(self.min + WPoint(self.area_gran["amplada"], self.area_gran["alçada"]+(self.alçada-self.area_gran["alçada"])/2))
        w.create_rectangle(p1.x, p1.y, p2.x, p2.y)

        p1 = wv.worldToView(self.max + WPoint(-self.area_gran["amplada"],-self.alçada+(self.alçada-self.area_gran["alçada"])/2))
        p2 = wv.worldToView(self.max + WPoint(0, -(self.alçada-self.area_gran["alçada"])/2))
        w.create_rectangle(p1.x, p1.y, p2.x, p2.y)

        #petites
        p1 = wv.worldToView(self.min + WPoint(0,(self.alçada-self.area_petita["alçada"])/2))
        p2 = wv.worldToView(self.min + WPoint(self.area_petita["amplada"], self.area_petita["alçada"]+(self.alçada-self.area_petita["alçada"])/2))
        w.create_rectangle(p1.x, p1.y, p2.x, p2.y)
        
        p1 = wv.worldToView(self.max + WPoint(-self.area_petita["amplada"],-self.alçada+(self.alçada-self.area_petita["alçada"])/2))
        p2 = wv.worldToView(self.max + WPoint(0, -(self.alçada-self.area_petita["alçada"])/2))
        w.create_rectangle(p1.x, p1.y, p2.x, p2.y)

        #porteries
        p1 = wv.worldToView(self.min + WPoint(-self.porteria["amplada"],(self.alçada-self.porteria["alçada"])/2))
        p2 = wv.worldToView(self.min + WPoint(0, self.porteria["alçada"]+(self.alçada-self.porteria["alçada"])/2))
        w.create_rectangle(p1.x, p1.y, p2.x, p2.y)
                
        p1 = wv.worldToView(self.max + WPoint(0,-self.alçada+(self.alçada-self.porteria["alçada"])/2))
        p2 = wv.worldToView(self.max + WPoint(self.porteria["amplada"], -(self.alçada-self.porteria["alçada"])/2))
        w.create_rectangle(p1.x, p1.y, p2.x, p2.y)
        



