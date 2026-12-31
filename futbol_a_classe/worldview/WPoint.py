from math import sqrt

class WPoint:
    def __init__(self, x=0.0, y=0.0):   #Podem cridar al contructor sense passar cap parametre fent el punt (0,0)
        self.x = x
        self.y = y

    #Calcula la distancia entre 2 WPoint's
    def distance(self, other):
        return math.sqrt((self.x - other.x)**2 + (self.y - other.y)**2)

    def __sub__(self, other):
        return WPoint(self.x - other.x, self.y - other.y)

    #Per mostrar els valors en cas de fer un print a un obejcte d'aquesta classe
    def __repr__(self):
        return f"({self.x},{self.y})"