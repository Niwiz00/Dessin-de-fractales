# Projet 4 écrit par MOISANT Lény TNSIB

# importation de math et Point
from math import *
from Point import *

class Vecteur:
    # initialise un objet Vecteur avec deux points A et B.
    def __init__(self,A,B):
        # Assigne les points A et B aux attributs correspondants de l'objet
        self.A, self.B = A, B
        #  Calcule les coordonnées en soustrayant les coordonnées de A de celles de B.
        self.x, self.y = B.x - A.x, B.y - A.y
    # méthode 'rot' qui effectue une rotation du vecteur autour de l'origine (0, 0) d'un angle donné en radians.
    def rot(self,angle):
        # Calcule la nouvelle valeur x après rotation
        x = int((cos(angle) * self.x - sin(angle) * self.y) / 3)
        # Calcule la nouvelle valeur y après rotation
        y = int((sin(angle) * self.x + cos(angle) * self.y) / 3)
        # Crée et retourne un nouveau vecteur représentant le vecteur après la rotation.
        return Vecteur(Point(0, 0), Point(x, y))
    # méthode 'homo' qui effectue une homothétie du vecteur par un facteur k
    def homo(self,k):
        # Multiplie x et y par le facteur k et convertit les résultats en entiers.
        x, y = int(self.x * k), int(self.y * k)
        # Crée et retourne un nouveau vecteur représentant le vecteur résultant de l'homothétie.
        return Vecteur(Point(0, 0), Point(x, y))
    #  méthode 'dessine' qui dessine le vecteur sur un canevas donné avec une couleur spécifiée.
    def dessine(self, canevas, couleur):
        # Récupère les coordonnées des points A et B du vecteur.
        xA, yA, xB, yB = self.A.x, self.A.y, self.B.x, self.B.y
        # dessine une ligne entre les points A et B avec la couleur et l'épaisseur spécifiées.
        canevas.create_line(xA, yA, xB, yB, fill=couleur, width=3)