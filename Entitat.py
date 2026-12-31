from futbol_a_classe.worldview.WPoint import *
from math import pi

class Entitat:
    def __init__(self, x, y, r = 1, vx = 0, vy = 0, color = "red"):
        self.centre = WPoint(x,y)
        self.v = WPoint(vx,vy)
        self.r, self.color = r, color

    def __repr__(self):
        return f"(centre = {self.centre}, r = {self.r}, v = {self.v}, color = {self.color})"

    def mou(self):
        self.centre = self.centre + self.v

    @property
    def vol(self):
        return pi*self.r*self.r

class Pilota(Entitat):
    def __init__(self, x, y, r = 0.5, vx = 0, vy = 0, color = "purple"):
        super().__init__(self, x, y, r, vx, vy, color)

class Jugador(Entitat):
    def __init__(self, x, y, r = 1, vx = 0, vy = 0, color = "red"):
        super().__init__(self, x, y, r, vx, vy, color)

    