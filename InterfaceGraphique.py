# Projet 4 écrit par MOISANT Lény TNSIB

# importation du module tkinter
from tkinter import *

# class qui initialiser et gérer la fenêtre principale dans l'interface graphique.
class InterfaceGraphique:
    def __init__(self):
        # Initialise la fenêtre principale
        self._fenetre = Tk()
        # Définit le titre de la fenêtre.
        self._fenetre.title('Projet n°4     TNSIB_Lény_MOISANT')
        # Configure la taille de la fenêtre et sa couleur de fond.
        self._fenetre.config(width=800, height=800, bg='lightgrey')
    # Accesseur pour renvoyer la fenêtre
    def donne_fenetre(self):
        return self._fenetre
    # boucle principale
    def mainloop(self):
        self._fenetre.mainloop()