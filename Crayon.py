# Projet 4 écrit par MOISANT Lény TNSIB

# Importation des modules nécessaires
from math import *
from Coord import *

# Permet de dessiner des lignes sur un canevas, avec une direction et un style donnés.
class Crayon:
    #  Initialisation d'un objet Crayon avec plusieurs paramètres
    def __init__(self, canevas, x,  y ,e = 2, c ='blue'):
        # Canevas sur lequel le crayon dessine
        self.canevas = canevas
        # # Position actuelle du crayon (Coord)
        self.pos = Coord(x , y)
        # Angle initial en degrés
        self.ang = 0
        # Direction initiale du crayon (horizontale, vers la droite)
        self.dir = Coord(1,0)
        # Épaisseur et couleur du trait
        self.e, self.c = e, c

        # Variables pour suivre les limites du dessin
        self.xmin = None
        self.xmax = None
        self.ymin = None
        self.ymax = None

    # Tourne le crayon d'un certain angle (en degrés)
    def tourne(self, angle):
        # Met à jour l'angle actuel
        self.ang = self.ang + angle
        # Calcule la nouvelle direction en utilisant les fonctions trigonométriques
        self.dir = Coord(cos((self.ang/180)*pi), sin((self.ang/180)*pi))

    # Fait avancer le crayon dans sa direction actuelle, en traçant une ligne sur le canevas.
    def avance(self,distance):
        # Enregistre la position actuelle du crayon
        p = self.pos
        # Calcule la nouvelle position après déplacement
        self.pos = self.pos + self.dir * distance
        # Trace une ligne sur le canevas entre l'ancienne et la nouvelle position
        self.canevas.create_line(p.x, p.y, self.pos.x, self.pos.y, width=self.e, fill=self.c)

        # Met à jour les limites du dessin (xmin, xmax, ymin, ymax)
        # Initialisation des limites si nécessaire
        if self.xmin == None:
            self.xmin = self.xmax = p.x
        if self.ymin == None:
            self.ymin = self.ymax = p.y

        # Met à jour les limites selon les nouvelles positions
        if p.x > self.xmax:
            self.xmax = p.x
        if p.y > self.ymax:
            self.ymax = p.y
        if self.pos.x > self.xmax:
            self.xmax = self.pos.x
        if self.pos.y > self.ymax:
            self.ymax = self.pos.y

        if p.x < self.xmin:
            self.xmin = p.x
        if p.y < self.ymin:
            self.ymin = p.y
        if self.pos.x < self.xmin:
            self.xmin = self.pos.x
        if self.pos.y < self.ymin:
            self.ymin = self.pos.y
