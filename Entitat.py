from worldview.WPoint import *
from math import pi

class Entitat:
    def __init__(self, x, y, r = 1, vx = 0, vy = 0, color = "red"):
        self.centre = WPoint(x,y)
        self.v = WPoint(vx,vy)
        self.r, self.color = r, color

    def __repr__(self):
        return f"(centre = {self.centre}, r = {self.r}, v = {self.v}, color = {self.color})"

    def mou(self, incr_temps):
        self.centre = self.centre + self.v*incr_temps

    def pinta(self,w,wv):
        p1 = wv.worldToView(self.centre + WPoint(-self.r, self.r))
        p2 = wv.worldToView(self.centre + WPoint(self.r, -self.r))
        w.create_oval(p1.x,p1.y,p2.x,p2.y, fill=f"{self.color}")

        

    @property
    def vol(self):
        return pi*self.r*self.r

class Pilota(Entitat):
    def __init__(self, x, y, r = 1, vx = 0, vy = 0, color = "purple"):
        super().__init__(x, y, r, vx, vy, color)

class Jugador(Entitat):
    def __init__(self, x, y, r = 3, vx = 0, vy = 0, color = "red"):
        super().__init__(x, y, r, vx, vy, color)

class Jugador_1(Jugador):
    def __init__(self, x, y, r = 3, vx = 0, vy = 0, color = "red"):
        super().__init__(x, y, r, vx, vy, color)

class Jugador_2(Jugador):
    def __init__(self, x, y, r = 3, vx = 0, vy = 0, color = "blue"):
        super().__init__(x, y, r, vx, vy, color)

class Porter(Jugador):
    def __init__(self, x=15, y= 44, r = 3, vx = 0, vy = 0, color = "red", moviment = 1):
        super().__init__(x, y, r, vx, vy, color)
        self.moviment = moviment

    def mou(self):
        if (self.moviment == 1):
            self.centre = self.centre + self.v