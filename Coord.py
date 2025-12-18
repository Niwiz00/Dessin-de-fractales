# Projet 4 écrit par MOISANT Lény TNSIB

class Coord:
    def __init__(self,i,j):
        #  Initialise une nouvelle instance de Coord avec les coordonnées x et y
        self.x = i 
        self.y = j 
    def __add__(self, other):
        #  Définit le comportement de l'opérateur + pour les instances de Coord
        #  renvoie une nouvelle instance de Coord résultant de l'addition.
        return Coord(self.x+ other.x, self.y+other.y)
    def __sub__(self, other):
        # Définit le comportement de l'opérateur - pour les instances de Coord.
        # Renvoie une nouvelle instance de Coord résultant de la soustraction.
        return Coord(self.x - other.x, self.y - other.y)
    def __mul__(self, other:int):
        # Définit le comportement de l'opérateur * pour les instances de Coord.
        # Renvoie une nouvelle instance de Coord avec les coordonnées multipliées.
        return Coord( self.x * other, self.y * other)
    def __eq__(self, other):
        # Définit le comportement de l'opérateur == pour les instances de Coord.
        # True si les coordonnées sont égales, sinon False.
        return self.x == other.x and self.y == other.y 
    def __str__(self):
        #  Définit la représentation en chaîne de caractères de l'objet Coord.
        #  Permet d'afficher les coordonnées sous la forme "(x ; y)".
        return "( "+str(self.x)+" ; "+str(self.y)+" )"