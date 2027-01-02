from math import sqrt

class WPoint:
    def __init__(self, x=0.0, y=0.0):   #Podem cridar al contructor sense passar cap parametre fent el punt (0,0)
        self.x = x
        self.y = y

    #Per mostrar els valors en cas de fer un print a un obejcte d'aquesta classe
    def __repr__(self):
        return f"({self.x},{self.y})"

    #Calcula la distancia entre 2 WPoint's
    def distance(self, other):
        return sqrt((self.x - other.x)**2 + (self.y - other.y)**2)

    def __sub__(self, other): #resto dos punts em dona el vector (punt) de other a self
        return WPoint(self.x - other.x, self.y - other.y)

    def __add__(self, other):
        return WPoint(self.x + other.x, self.y + other.y) #sumo un punt (self) i un vector (other) i em torna el punt traslladat

    def __mul__(self, escalar):
        return WPoint(self.x * escalar, self.y * escalar)
    
    def __rmul__(self, escalar):
            return WPoint(self.x * escalar, self.y * escalar)