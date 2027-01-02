from worldview.WPoint import *
from worldview.VPoint import *
from worldview.WorldView import *
import tkinter as tk

class Camp:

    def __init__(self, params):
        Camp.params = params
        self.min = WPoint(params["punt_inicial"]["x"], params["punt_inicial"]["y"])
        self.max = WPoint(params["punt_inicial"]["x"] + params["amplada"], params["punt_inicial"]["y"] + params["alçada"])

    def pinta(self, w, wv):

        #Rectangle del camp (horitzontal)
        vMin = wv.worldToView(self.min)
        vMax = wv.worldToView(self.max)

        w.create_rectangle(vMin.x,vMin.y,vMax.x,vMax.y,fill="#3DD675",)

        #linia del mig
        wbaix = WPoint((self.min.x + self.max.x)/2, self.min.y)
        wdalt = WPoint((self.min.x + self.max.x)/2, self.max.y)
        vbaix, vdalt = wv.worldToView(wbaix), wv.worldToView(wdalt)

        w.create_line(vbaix.x,vbaix.y,vdalt.x,vdalt.y)

        #rodona del mitg
        wmig = WPoint((self.min.x + self.max.x)/2, (self.min.y + self.max.y)/2)
        wp1r = WPoint(wmig.x - Camp.params["radi_centre"], wmig.y + Camp.params["radi_centre"])
        wp2r = WPoint(wmig.x + Camp.params["radi_centre"], wmig.y - Camp.params["radi_centre"])
        vp1r, vp2r = wv.worldToView(wp1r), wv.worldToView(wp2r)
        w.create_oval(vp1r.x, vp1r.y,vp2r.x,vp2r.y)

        # areas grans

        p1 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"], Camp.params["punt_inicial"]["y"] + (Camp.params["alçada"] - Camp.params["area_gran"]["alçada"])/2))
        p2 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"]+ Camp.params["area_gran"]["amplada"], Camp.params["punt_inicial"]["y"] + (Camp.params["alçada"] + Camp.params["area_gran"]["alçada"])/2))
        w.create_rectangle(p1.x, p1.y, p2.x, p2.y)

        p1 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"]+Camp.params["amplada"]- Camp.params["area_gran"]["amplada"], Camp.params["punt_inicial"]["y"] + (Camp.params["alçada"] - Camp.params["area_gran"]["alçada"])/2))
        p2 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"]+ Camp.params["amplada"], Camp.params["punt_inicial"]["y"] + (Camp.params["alçada"] + Camp.params["area_gran"]["alçada"])/2))
        w.create_rectangle(p1.x, p1.y, p2.x, p2.y)

        #petites
        p1 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] + (Camp.params["amplada"] - Camp.params["area_petita"]["amplada"])/2, Camp.params["punt_inicial"]["y"]))
        p2 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] + (Camp.params["amplada"] + Camp.params["area_petita"]["amplada"])/2, Camp.params["punt_inicial"]["y"] + Camp.params["area_petita"]["alçada"]))
        w.create_rectangle(p1.x, p1.y, p2.x, p2.y)

        p1 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] + (Camp.params["amplada"] - Camp.params["area_petita"]["amplada"])/2, Camp.params["punt_inicial"]["y"] + Camp.params["alçada"]))
        p2 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] + (Camp.params["amplada"] + Camp.params["area_petita"]["amplada"])/2, Camp.params["punt_inicial"]["y"] + Camp.params["alçada"] - Camp.params["area_petita"]["alçada"]))
        w.create_rectangle(p1.x, p1.y, p2.x, p2.y)

        #porteries
        p1 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] + (Camp.params["amplada"] - Camp.params["porteria"]["amplada"])/2, Camp.params["punt_inicial"]["y"]))
        p2 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] + (Camp.params["amplada"] + Camp.params["porteria"]["amplada"])/2, Camp.params["punt_inicial"]["y"] - Camp.params["porteria"]["alçada"]))
        w.create_rectangle(p1.x, p1.y, p2.x, p2.y)

        p1 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] + (Camp.params["amplada"] - Camp.params["porteria"]["amplada"])/2, Camp.params["punt_inicial"]["y"] + Camp.params["alçada"]))
        p2 = wv.worldToView(WPoint(Camp.params["punt_inicial"]["x"] + (Camp.params["amplada"] + Camp.params["porteria"]["amplada"])/2, Camp.params["punt_inicial"]["y"] + Camp.params["alçada"] + Camp.params["porteria"]["alçada"]))
        w.create_rectangle(p1.x, p1.y, p2.x, p2.y)
        



