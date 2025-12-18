# Projet 4 écrit par MOISANT Lény TNSIB

# Importation des modules nécessaires
from Vecteur import *
from Pile_File import *
from Crayon import *

# Fonction qui génère un L-système en suivant une règle donnée
def L_systeme(regle, n, F1=File()):
    # Génère une séquence L-système en appliquant les règles de substitution n fois.
    # Si la file est vide, on initialise avec la séquence de départ
    if F1.est_vide() :
        for c in regle['début']:
            # Ajout des caractères de départ à la file
            F1.enfile(c)
    # Condition d'arrêt : aucune itération restante
    if n == 0:
        return F1
    # Nouvelle file pour stocker la séquence transformée
    F2 = File()
    while not F1.est_vide():
        # Défilement d'un élément
        a = F1.defile()
        # Application des règles de transformation
        for c in regle[a]:
            # Ajout du résultat à la nouvelle file
            F2.enfile(c)
    # Récursivité pour réduire n
    return L_systeme(regle,n-1,F2)

# Fonction pour dessiner une figure à partir d'une séquence L-système
def DessineLS(canevas, file, coord, couleur, taille_deplacement_crayon, angle, ratio = 1):
    # Dessine un L-système sur un canevas en utilisant un crayon.
    # Initialisation du crayon
    crayon = Crayon(canevas, coord.x, coord.y, 2, couleur)
    # Parcours de la séquence
    for i in file.valeurs:
        # Instruction pour tourner à droite
        if i == 'D':
            crayon.tourne(angle)
        # Instruction pour tourner à gauche
        elif i == 'G':
            crayon.tourne(-angle)
        # Par défaut, le crayon avance
        else:
            crayon.avance(taille_deplacement_crayon * ratio)
    # Retour des limites du dessin pour potentiellement adapter le canevas
    return crayon.xmin, crayon.ymin, crayon.xmax, crayon.ymax

# Fonction pour dessiner un motif basé sur des pliages
def DessinePliages(canevas, pliages, coord, couleur, taille_deplacement_crayon, angle, ratio = 1, initial_angle = 0):
    # Dessine une figure en fonction d'une séquence de pliages sur un canevas.
    # Initialisation du crayon
    mon_crayon = Crayon(canevas, coord.x, coord.y, 2, couleur)
    # Orientation initiale du crayon
    mon_crayon.tourne(initial_angle)
    # Premier déplacement
    mon_crayon.avance(taille_deplacement_crayon * ratio)
    # Parcours de la séquence
    while not pliages.est_vide():
        # Lecture de l'instruction
        a = pliages.defile()
        # Tourner à droite
        if a == "D":
            mon_crayon.tourne(angle)
        # Tourner à gauche
        if a == "G":
            mon_crayon.tourne(-angle)
        # Avancer après chaque instruction
        mon_crayon.avance(taille_deplacement_crayon * ratio)

    return mon_crayon.xmin, mon_crayon.ymin, mon_crayon.xmax, mon_crayon.ymax

# Fonction pour ajuster les dimensions du dessin au canevas
def calibrage(xmin, ymin, xmax, ymax):
    # Calibre le dessin pour qu'il s'ajuste à une zone prédéfinie sur le canevas.
    # Largeur totale du dessin
    largeur = xmax - xmin
    # Hauteur totale du dessin
    hauteur = ymax - ymin

    ratio_largeur = 500000
    ratio_hauteur = 500000

    # On veut dessiner dans une zone du canevas entouré par 25 pixels qu'on ne remplie pas, on calcule alors les ratios
    # de hauteur et largeur.
    if largeur != 0:
        ratio_largeur = 450 / largeur

    if hauteur != 0:
        ratio_hauteur = 650 / hauteur

    # si les deux ratios sont inchangés par le calcul, on ne touche à rien
    if ratio_largeur == 500000 and ratio_hauteur == 500000:
        return Coord(0,0), 1

    # On initialise le décalage en x ou en y pour centrer la fractale
    decalage_x = 0
    decalage_y = 0

    # On garde le ratio le plus petit pour que la figure rentre bien dans la zone dans le canevas
    ratio = ratio_largeur
    if ratio > ratio_hauteur:
        ratio = ratio_hauteur
        # On calcule le décalage en x car c'est le ratio de hauteur qui est utilisé
        decalage_x = (450 - largeur * ratio) / 2
    else:
        # On calcule le décalage en y car c'est le ratio de largeur qui est utilisé
        decalage_y = (650 - hauteur * ratio) / 2

    # on calcule les nouvelles coordonnées du (0,0) par rapport au xmin et ymin
    nouveau_x = 0
    nouveau_y = 0

    if xmin < 0:
        nouveau_x = - xmin

    if ymin < 0:
        nouveau_y = - ymin

    # Ajout des marges de 25 pixels
    coord = Coord(nouveau_x, nouveau_y) * ratio + Coord(25 + decalage_x, 25 + decalage_y)
    # Renvoie les coordonnées de départ et son ratio
    return coord, ratio


class Sierpinski:

    def __init__(self):
        # Initialisation des sommets du triangle de base pour le Sierpinski
        self.A, self.B, self.C = {'x': 5, 'y': 545}, {'x': 250, 'y': 155}, {'x': 495, 'y': 545}
        # Règles (L-systems) pour générer les motifs
        self.regle_lsystems = {'début': 'A', 'A': 'GBDADBG', 'B': 'DAGBGAD', 'D': 'D', 'G': 'G'}
        # Coordonnées de départ pour les L-systems et les pliages
        self.coord_lsystems = Coord(0,0)
        self.coord_pliages = Coord(0,0)
        # Taille initiale de déplacement du "crayon" pour dessiner
        self.taille_initiale_deplacement_crayon = 100
        # Angle utilisé pour les rotations dans les dessins
        self.angle = 60

    def donne_min(self, mode_generation):
        # Retourne la profondeur minimale de récursivité ou d'itération
        return 1

    def donne_max(self, mode_generation):
        # Retourne la profondeur maximale de récursivité ou d'itération
        return 7

    # Recursif
    # Méthode utilitaire pour calculer le milieu de deux points
    def Milieu(self, A, B):
        # Retourne les coordonnées du point situé au milieu des points A et B
        return {'x':(A['x']+B['x'])//2,'y':(A['y']+B['y'])//2}

    # Dessin récursif du triangle de Sierpinski
    def Sierpinsky(self, canevas, couleur, A, B, C, n):
        # Si n == 0, dessine le triangle formé par les points A, B et C
        if n == 0:
            canevas.create_polygon(A['x'],A['y'],B['x'],B['y'],C['x'],C['y'], outline = couleur, fill = couleur)
        else:
            # Divise le triangle en trois plus petits triangles et applique récursivement
            self.Sierpinsky(canevas, couleur, A, self.Milieu(A,B), self.Milieu(A,C), n - 1)
            self.Sierpinsky(canevas, couleur, B, self.Milieu(B,A), self.Milieu(B,C), n - 1)
            self.Sierpinsky(canevas, couleur, C, self.Milieu(C,A), self.Milieu(C,B), n - 1)

    # Pliages
    # Génération d'une séquence de pliages pour le Sierpinski
    def PliageSierpinsky(self, n, chemin=File()):
        # Initialisation du chemin de base si vide
        if chemin.est_vide():
            chemin = File()
            for i in range(2): chemin.enfile("D")
        # Cas de base : retourne le chemin si n == 0
        if n == 0: return chemin
        # Règles de transformation pour les directions (D -> G et G -> D)
        D, F1, F2, F3 = {"D": "G", "G": "D"}, File(), File(), File()
        # Sépare le chemin actuel en trois parties transformées
        while not chemin.est_vide():
            c = chemin.defile()
            F1.enfile(D[c])
            F2.enfile(c)
            F3.enfile(D[c])
        # Ajoute les directions finales après les transformations
        F1.enfile("D")
        while not F2.est_vide():
            c = F2.defile()
            F1.enfile(c)
        F1.enfile("D")
        while not F3.est_vide():
            c = F3.defile()
            F1.enfile(c)
        # Appelle récursivement pour les niveaux suivants
        return self.PliageSierpinsky(n - 1, F1)

    # Dessin du triangle de Sierpinski de manière récursive
    def dessine_recursif(self, canevas, couleur, nombre_iterations):
        # Appelle la méthode récursive pour dessiner le triangle
        self.Sierpinsky(canevas, couleur, self.A, self.B, self.C, nombre_iterations)

    # Dessin du triangle de Sierpinski avec les L-systems
    def dessine_lsystems(self, canevas, couleur, nombre_iterations):
        # Génération de la chaîne L-systems pour le nombre d'itérations donné
        lsystem = L_systeme(self.regle_lsystems, nombre_iterations)

        # Dessine une première fois dans la couleur du fond ("invisible") pour avoir les coordonnées du rectangle
        # qui contient la fractale
        xmin, ymin, xmax, ymax = DessineLS(canevas, lsystem, self.coord_lsystems, 'beige',
                                           self.taille_initiale_deplacement_crayon, self.angle)

        # Calcule les nouvelles coordonnées de démarrage de la fractale et le bon ratio pour que celà s'affiche dans
        # le canevas
        coord, ratio = calibrage(xmin, ymin, xmax, ymax)

        # On redessine avec la bonne couleur, le ratio et aux bonnes coordonnées
        DessineLS(canevas, lsystem, coord, couleur,  self.taille_initiale_deplacement_crayon, self.angle, ratio)


    def dessine_pliages(self, canevas, couleur, nombre_iterations):
        # Génère les instructions pour les pliages de Sierpiński en fonction du nombre d'itérations
        pliages = self.PliageSierpinsky(nombre_iterations)
        # Détermine l'angle initial de rotation en fonction du nombre d'itérations.
        # Si le nombre d'itérations est pair, l'angle initial est ajusté pour garantir une orientation correcte.
        initial_angle = 0
        if nombre_iterations % 2 == 0:
            initial_angle = -60

        # Dessine une première fois dans la couleur du fond ("invisible") pour avoir les coordonnées du rectangle
        # qui contient la fractale
        xmin, ymin, xmax, ymax = DessinePliages(canevas, pliages, self.coord_pliages, 'beige',
                                                self.taille_initiale_deplacement_crayon, self.angle, 1, initial_angle)

        # Calcule les nouvelles coordonnées de démarrage de la fractale et le bon ratio pour que celà s'affiche dans
        # le canevas
        coord, ratio = calibrage(xmin, ymin, xmax, ymax)

        pliages = self.PliageSierpinsky(nombre_iterations)

        # On redessine avec la bonne couleur, le ratio et aux bonnes coordonnées
        DessinePliages(canevas, pliages, coord, couleur, self.taille_initiale_deplacement_crayon, self.angle, ratio,
                                                initial_angle)

class FloconDeKoch:
    # Le constructeur initialise les trois points formant le triangle de départ
    # et définit les règles du système L-système ainsi que les autres paramètres pour le dessin.
    def __init__(self):
        # Initialisation des trois points formant le triangle de base (A1, A2, A3)
        self.A1, self.A2, self.A3 = Point(10, 480), Point(240, 100), Point(490, 480)
        # Définition des règles L-système pour générer le flocon de Koch
        self.regle_lsystems = {"début": 'B', 'B' : 'GADDADDA', 'A': 'AGADDAGA', 'D':'D','G':'G'}
        # Coordonnées initiales du système de coordonnées L-system
        self.coord_lsystems = Coord(0,0)
        # Taille de déplacement initiale du crayon
        self.taille_initiale_deplacement_crayon = 10
        # Angle utilisé pour les pliages
        self.angle = 60

    # Retourne la valeur minimale du nombre d'itérations pour la génération de la fractale.
    def donne_min(self, mode_generation):
        return 1

    # Retourne la valeur maximale du nombre d'itérations pour la génération de la fractale.
    def donne_max(self, mode_generation):
        return 8

    # Recursif
    # Méthode récursive pour dessiner un segment de la fractale
    def Segment(self, canevas, couleur, A1,A2,n):
        # Calcul du vecteur entre les points A1 et A2
        V = Vecteur(A1, A2)
        # Cas de base : si n == 0, on dessine simplement le segment
        if n==0:
            V.dessine(canevas, couleur)
        else:
            # Calcul des nouveaux points A4, A5 et A3 qui définissent les "coins" du flocon
            A4 = Point(A1.x + V.homo(1/3).x , A1.y + V.homo(1/3).y)
            A5 = Point(A1.x + V.homo(2/3).x , A1.y + V.homo(2/3).y)
            A3 = Point(A4.x + V.rot(pi/3).x , A4.y + V.rot(pi/3).y)
            # Appels récursifs pour dessiner les 4 segments du flocon
            self.Segment(canevas, couleur, A1,A4,n-1)
            self.Segment(canevas, couleur, A4,A3,n-1)
            self.Segment(canevas, couleur, A3,A5,n-1)
            self.Segment(canevas, couleur, A5,A2,n-1)

    # Méthode pour dessiner la fractale de manière récursive
    def dessine_recursif(self, canevas, couleur, nombre_iterations):
        # Dessine les 3 côtés du triangle en appelant la méthode Segment pour chaque côté
        self.Segment(canevas, couleur, self.A2, self.A1, nombre_iterations - 1)
        self.Segment(canevas, couleur, self.A1, self.A3, nombre_iterations - 1)
        self.Segment(canevas, couleur, self.A3, self.A2, nombre_iterations - 1)

    # Méthode pour dessiner la fractale en utilisant les règles du L-système
    def dessine_lsystems(self, canevas, couleur, nombre_iterations):
        # Création de l'objet L-systeme avec les règles définies et le nombre d'itérations
        lsystem = L_systeme(self.regle_lsystems, nombre_iterations)

        # Dessine une première fois dans la couleur du fond ("invisible") pour avoir les coordonnées du rectangle
        # qui contient la fractale
        xmin, ymin, xmax, ymax = DessineLS(canevas, lsystem, self.coord_lsystems, 'beige',
                                           self.taille_initiale_deplacement_crayon, self.angle)

        # Calcule les nouvelles coordonnées de démarrage de la fractale et le bon ratio pour que celà s'affiche dans
        # le canevas
        coord, ratio = calibrage(xmin, ymin, xmax, ymax)

        # On redessine avec la bonne couleur, le ratio et aux bonnes coordonnées
        DessineLS(canevas, lsystem, coord, couleur, self.taille_initiale_deplacement_crayon, self.angle, ratio)

########################################################################################################################

class CourbeDuDragon:
    # Initialisation de la classe CourbeDuDragon avec les règles de lystems et les paramètres nécessaires pour le dessin.
    def __init__(self):
        # Définition des règles du système de Lindenmayer (L-système) pour générer la courbe du dragon
        self.regle_lsystems = {"début": 'CA', 'A': 'AGBCG', 'B': 'DCADB', 'C': 'C', 'D':'D','G':'G'}
        # Coordonnées initiales pour le système L
        self.coord_lsystems = Coord(0, 0)
        # Coordonnées initiales pour les pliages
        self.coord_pliages = Coord(0, 0)
        # Taille initiale du déplacement du crayon pour dessiner
        self.taille_initiale_deplacement_crayon = 120
        # Angle de rotation pour le L-système, utilisé dans les dessins
        self.angle = 90

    # Retourne la valeur minimale d'itérations pour la génération de la courbe
    def donne_min(self, mode_generation):
        return 1

    # Retourne la valeur maximale d'itérations pour la génération de la courbe
    def donne_max(self, mode_generation):
        return 13

    # Pliages
    # Méthode récursive pour réaliser le pliage du dragon
    # La méthode génère la séquence de caractères associée à la courbe du dragon
    def PliageDragon(self, n, chemin=File()):
        # Si la file est vide, on initialise le chemin avec "D" (début de la courbe)
        if chemin.est_vide():
            chemin = File()
            chemin.enfile("D")
        # Si 'n' est égal à 0, on retourne le chemin actuel
        if n == 0:
            return chemin
        # Dictionnaire des transformations pour chaque caractère
        D, F, P = {"D": "G", "G": "D"}, File(), Pile()
        # On applique les transformations de manière itérative
        while not chemin.est_vide():
            c = chemin.defile()
            # Ajoute l'élément courant à la file F
            F.enfile(c)
            # Applique la règle de transformation et empile le résultat
            P.empile(D[c])
        # Ajoute un "D" à la fin de la file F
        F.enfile("D")
        # Dépile la pile P et ajoute les éléments dans F.
        while not P.est_vide():
            c = P.depile()
            F.enfile(c)
        # Appel récursif pour itérer n fois
        return self.PliageDragon(n - 1, F)


    def dessine_lsystems(self, canevas, couleur, nombre_iterations):
        # Crée une instance du système de Lindenmayer avec les règles définies et le nombre d'itérations spécifié
        lsystem = L_systeme(self.regle_lsystems, nombre_iterations)

        # Dessine une première fois dans la couleur du fond ("invisible") pour avoir les coordonnées du rectangle
        # qui contient la fractale
        xmin, ymin, xmax, ymax = DessineLS(canevas, lsystem, self.coord_lsystems, 'beige',
                                           self.taille_initiale_deplacement_crayon, self.angle)

        # Calcule les nouvelles coordonnées de démarrage de la fractale et le bon ratio pour que celà s'affiche dans
        # le canevas
        coord, ratio = calibrage(xmin, ymin, xmax, ymax)

        # On redessine avec la bonne couleur, le ratio et aux bonnes coordonnées
        DessineLS(canevas, lsystem, coord, couleur, self.taille_initiale_deplacement_crayon, self.angle, ratio)


    def dessine_pliages(self, canevas, couleur, nombre_iterations):

        # Dessine une première fois dans la couleur du fond ("invisible") pour avoir les coordonnées du rectangle
        # qui contient la fractale
        xmin, ymin, xmax, ymax = DessinePliages(canevas, self.PliageDragon(nombre_iterations), self.coord_pliages, 'beige',
                            self.taille_initiale_deplacement_crayon, self.angle)

        # Calcule les nouvelles coordonnées de démarrage de la fractale et le bon ratio pour que celà s'affiche dans
        # le canevas
        coord, ratio = calibrage(xmin, ymin, xmax, ymax)

        # Redessine la fractale avec la couleur choisie, en utilisant le ratio et les coordonnées ajustées.
        DessinePliages(canevas, self.PliageDragon(nombre_iterations), coord, couleur,
                       self.taille_initiale_deplacement_crayon, self.angle, ratio)



class FractalePersonalisee:
    def __init__(self):
        # Initialise les règles du L-système, les coordonnées initiales, la taille du déplacement, et l'angle
        self.regle_lsystems = {}
        self.coord_lsystems = Coord(0, 0)
        self.taille_initiale_deplacement_crayon = 10
        # L'angle sera défini par l'utilisateur.
        self.angle = None

    def donne_min(self, mode_generation):
        # Retourne la valeur minimale des itérations pour générer une fractale
        return 1

    def donne_max(self, mode_generation):
        # Retourne la valeur maximale des itérations pour générer une fractale
        return 10

    def dessine_lsystems(self, canevas, couleur, nombre_iterations):
        # Vérifie que l'angle et les règles du L-système sont correctement définis avant de continuer
        if self.angle == None or len(self.regle_lsystems) < 1:
            # Si l'angle ou les règles sont absents, la méthode s'arrête
            return
        # Crée une instance du système de Lindenmayer avec les règles et le nombre d'itérations
        lsystem = L_systeme(self.regle_lsystems, nombre_iterations)

        # Dessine une première fois dans la couleur du fond ("invisible") pour avoir les coordonnées du rectangle
        # qui contient la fractale
        xmin, ymin, xmax, ymax = DessineLS(canevas, lsystem, self.coord_lsystems, 'beige',
                                           self.taille_initiale_deplacement_crayon, self.angle)

        # Calcule les nouvelles coordonnées de démarrage de la fractale et le bon ratio pour que celà s'affiche dans
        # le canevas
        coord, ratio = calibrage(xmin, ymin, xmax, ymax)

        # On redessine avec la bonne couleur, le ratio et aux bonnes coordonnées
        DessineLS(canevas, lsystem, coord, couleur, self.taille_initiale_deplacement_crayon, self.angle, ratio)
