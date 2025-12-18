# Projet 4 écrit par MOISANT Lény TNSIB

# Importation des modules et classes nécessaires pour l'interface graphique et la génération de fractales
from InterfaceGraphique import *
from Bouton import *
from Fractales import *

# Initialisation de l'interface graphique
interface = InterfaceGraphique()

# Définition des modes de génération des fractales
mode_generation_recursif = 1
mode_generation_lsystems = 2
mode_generation_pliages = 3
nombre_iterations = 4

# Initialisation des paramètres de génération
mode_generation = mode_generation_recursif
fractale = Sierpinski()
nombre_iterations_min = 0
nombre_iterations_max = 0

# Création d'un texte d'affichage du nombre d'itérations dans l'interface
texte_iterations = Label(interface.donne_fenetre(),text=nombre_iterations,bg='lightgrey',font=('bold',20))
texte_iterations.place(x=640,y=220)

# Fonction pour initialiser les variables liées au mode de génération et aux itérations
def initialise_variables():
    global nombre_iterations_min, nombre_iterations_max, nombre_iterations
    # Récupère les valeurs min et max d'itérations pour le mode de génération courant
    nombre_iterations_min = fractale.donne_min(mode_generation)
    nombre_iterations_max = fractale.donne_max(mode_generation)
    # Réinitialise le nombre d'itérations à 4.
    nombre_iterations = 4
    # Met à jour le texte affichant le nombre d'itérations
    texte_iterations.config(text=nombre_iterations)

# Fonction pour dessiner la fractale sur un canevas
def dessine():
    # Création d'un canevas pour afficher la fractale
    canevas = Canvas(interface.donne_fenetre(), width=500, height=700, bg='beige')
    canevas.place(x=30, y=50)
    # Dessin en fonction du mode de génération sélectionné
    if mode_generation == mode_generation_recursif:
        # Dessine une fractale générée récursivement en rouge
        fractale.dessine_recursif(canevas, 'red', nombre_iterations)
    elif mode_generation == mode_generation_lsystems:
        # Dessine une fractale générée par L-système en vert
        fractale.dessine_lsystems(canevas, 'green', nombre_iterations)
    else:
        # Dessine une fractale générée par pliages en bleu
        fractale.dessine_pliages(canevas, 'blue', nombre_iterations)

# Fonction pour changer le mode de génération des fractales
def change_mode(mode):
    global mode_generation
    # Mode récursif
    if mode == "1":
        mode_generation = mode_generation_recursif
        texte_mode_selectionne.config(text="Récursif")
        # Met à jour les boutons d'interface pour indiquer le mode sélectionné
        bouton_mode_1.selectionne()
        bouton_mode_2.desselectionne()
        bouton_mode_3.desselectionne()
        # Affiche les boutons et options spécifiques au mode récursif
        bouton_fractale_flocon_de_koch.affiche()
        if bouton_fractale_personalisee.est_visible():
            # Réinitialise la fractale si le bouton "personnalisée" est visible et sélectionné
            if bouton_fractale_personalisee.est_selectionne():
                change_fractale("Sierpinsky")
            bouton_fractale_personalisee.cache()
        if bouton_fractale_courbe_du_dragon.est_visible():
            if bouton_fractale_courbe_du_dragon.est_selectionne():
                change_fractale("Sierpinsky")
            bouton_fractale_courbe_du_dragon.cache()
    # Mode L-systèmes
    elif mode == "2":
        mode_generation = mode_generation_lsystems
        texte_mode_selectionne.config(text="L-système")
        bouton_mode_1.desselectionne()
        # Met à jour les boutons d'interface pour indiquer le mode sélectionné
        bouton_mode_2.selectionne()
        bouton_mode_3.desselectionne()
        bouton_fractale_personalisee.affiche()
        bouton_fractale_flocon_de_koch.affiche()
        # Change la position du bouton "courbe du dragon"
        bouton_fractale_courbe_du_dragon.bouge(570, 400)
    else:
        # Mode pliages
        mode_generation = mode_generation_pliages
        texte_mode_selectionne.config(text="Pliages")
        bouton_mode_1.desselectionne()
        bouton_mode_2.desselectionne()
        # Met à jour les boutons d'interface pour indiquer le mode sélectionné
        bouton_mode_3.selectionne()
        if bouton_fractale_personalisee.est_visible():
            if bouton_fractale_personalisee.est_selectionne():
                change_fractale("Sierpinsky")
            bouton_fractale_personalisee.cache()
        if bouton_fractale_flocon_de_koch.est_visible():
            if bouton_fractale_flocon_de_koch.est_selectionne():
                change_fractale("Sierpinsky")
            bouton_fractale_flocon_de_koch.cache()
        # Change la position du bouton "courbe du dragon"
        bouton_fractale_courbe_du_dragon.bouge(570, 350)

    # Réinitialise les variables pour le nouveau mode
    initialise_variables()
    # Redessine la fractale avec le nouveau mode
    dessine()

def change_fractale(nom_fractale):
    # Déclaration de la variable globale fractale pour pouvoir la modifier dans cette fonction
    global fractale
    # Réinitialisation des champs d'entrée et des éléments spécifiques à la fractale personnalisée
    texte_mot_depart.place_forget()
    entree_mot_depart.place_forget()
    texte_regle_a.place_forget()
    entree_regle_a.place_forget()
    texte_regle_b.place_forget()
    entree_regle_b.place_forget()
    texte_angle.place_forget()
    entree_angle.place_forget()
    bouton_dessine_personalisee.cache()

    # Si la fractale sélectionnée est le triangle de Sierpinski
    if nom_fractale == "Sierpinsky":
        # Crée une instance de la classe Sierpinski
        fractale = Sierpinski()
        # Sélectionne visuellement le bouton correspondant
        bouton_fractale_sierpinsky.selectionne()
        # Désélectionne les autres boutons
        bouton_fractale_flocon_de_koch.desselectionne()
        bouton_fractale_courbe_du_dragon.desselectionne()
        bouton_fractale_personalisee.desselectionne()
        # Initialise les variables liées à la fractale
        initialise_variables()
        # Met à jour l'affichage pour dessiner la nouvelle fractal
        dessine()
    # Si la fractale sélectionnée est le flocon de Koch
    elif nom_fractale == "Flocon de Koch":
        # Crée une instance de la classe FloconDeKoch
        fractale = FloconDeKoch()
        bouton_fractale_sierpinsky.desselectionne()
        # Sélectionne le bouton correspondant
        bouton_fractale_flocon_de_koch.selectionne()
        bouton_fractale_courbe_du_dragon.desselectionne()
        bouton_fractale_personalisee.desselectionne()
        initialise_variables()
        dessine()
    # Si la fractale sélectionnée est la courbe du Dragon
    elif nom_fractale == "Courbe du Dragon":
        # Crée une instance de la classe CourbeDuDragon
        fractale = CourbeDuDragon()
        bouton_fractale_sierpinsky.desselectionne()
        bouton_fractale_flocon_de_koch.desselectionne()
        # Sélectionne le bouton correspondant
        bouton_fractale_courbe_du_dragon.selectionne()
        bouton_fractale_personalisee.desselectionne()
        initialise_variables()
        dessine()
    # Si la fractale sélectionnée est une fractale personnalisée
    elif nom_fractale == "Personalisée":
        # Crée une instance de la classe FractalePersonalisee
        fractale = FractalePersonalisee()
        bouton_fractale_sierpinsky.desselectionne()
        bouton_fractale_flocon_de_koch.desselectionne()
        bouton_fractale_courbe_du_dragon.desselectionne()
        # Sélectionne le bouton correspondant
        bouton_fractale_personalisee.selectionne()
        # Affiche les champs nécessaires pour personnaliser la fractale
        texte_mot_depart.place(x=590, y=500)
        entree_mot_depart.place(x=590, y=520)
        texte_regle_a.place(x=590, y=550)
        entree_regle_a.place(x=590, y=570)
        texte_regle_b.place(x=590, y=600)
        entree_regle_b.place(x=590, y=620)
        texte_angle.place(x=590, y=650)
        entree_angle.place(x=590, y=670)
        # Affiche le bouton "Dessiner"
        bouton_dessine_personalisee.affiche()
        initialise_variables()
        # Met à jour l'affichage pour dessiner la fractale personnalisée
        dessine()

def est_compose_de(element, caracteres_autorises):
    # Verification des paramètres qui ne peuvent être vide
    if len(element) == 0 or len(caracteres_autorises) == 0:
        return False

    # Parcours chaque caractère pour s'assurer qu'il appartient à la liste autorisée (1234567890).
    for i in element:
        if i not in caracteres_autorises:
            # False si l'élément n'est pas un nombre valide.
            return False
    # True si l'élément est un nombre valide.
    return True

def valide_personalisee(titre_bouton):
    # Réinitialise les variables nécessaires pour une personnalisation
    initialise_variables()
    # Vérification du champ "Mot de départ"
    # Message d'instruction par défaut
    texte_mot_depart.config(text="Mot de départ:")
    # Réinitialise les couleurs en cas d'erreur précédente
    entree_mot_depart.config(bg="white", fg="black")
    # Récupère et met en majuscule le texte saisi
    mot_depart = entree_mot_depart.get().upper()
    # Vérifie que seuls les caractères autorisés sont utilisés
    if not est_compose_de(mot_depart, 'ABDG'):
        # Affiche une erreur visuelle
        entree_mot_depart.config(bg="red", fg="white")
        # Affiche un message d'er
        texte_mot_depart.config(text="Mot de départ: Texte non vide ex [ABDG]")
        return

    # Vérification de la "Règle A"
    # Message d'instruction par défaut
    texte_regle_a.config(text="Règle A:")
    # Réinitialise les couleurs en cas d'erreur précédente
    entree_regle_a.config(bg="white", fg="black")
    # Récupère et met en majuscule le texte saisi
    regle_a = entree_regle_a.get().upper()
    # Vérifie que seuls les caractères autorisés sont utilisés
    if not est_compose_de(regle_a, 'ABDG'):
        # Affiche une erreur visuelle
        entree_regle_a.config(bg="red", fg="white")
        # Affiche un message d'erreur
        texte_regle_a.config(text="Règle A: Texte non vide ex [ABDG]")
        return

    # Vérification de la "Règle B"
    # Message d'instruction par défaut
    texte_regle_b.config(text="Règle B:")
    # Réinitialise les couleurs en cas d'erreur précédente
    entree_regle_b.config(bg="white", fg="black")
    # Récupère et met en majuscule le texte saisi
    regle_b = entree_regle_b.get().upper()
    # Vérifie que seuls les caractères autorisés sont utilisés
    if not est_compose_de(regle_b, 'ABDG'):
        # Affiche une erreur visuelle
        entree_regle_b.config(bg="red", fg="white")
        # Affiche un message d'erreur
        texte_regle_b.config(text="Règle B: Texte non vide ex [ABDG]")
        return

    # Vérification de l'angle saisi
    # Message d'instruction par défaut
    texte_angle.config(text="Angle:")
    # Récupère l'angle saisi
    angle = entree_angle.get()
    # Vérifie que l'angle est composé uniquement de chiffres
    if est_compose_de(angle, '0123456789'):
        # Réinitialise les couleurs en cas d'erreur précédente
        entree_angle.config(bg="white", fg="black")
        # Convertit l'angle en entier
        angle = int(angle)
    else:
        # Affiche une erreur visuelle
        entree_angle.config(bg="red", fg="white")
        # Affiche un message d'erreur
        texte_angle.config(text="Angle: Entier positif")
        return

    # Met à jour les règles du L-système et l'angle de la fractale personnalisée
    fractale.regle_lsystems = {"début": mot_depart, 'A': regle_a, 'B': regle_b, 'D':'D','G':'G'}
    fractale.angle = angle
    # Dessine la fractale avec les nouvelles règles et paramètres
    dessine()

def change_taille(operation):
    global nombre_iterations
    # Décrémente ou incrémente le nombre d'itérations en fonction de l'opération choisie
    if operation == "-":
        nombre_iterations = nombre_iterations - 1
        # S'assure que le nombre d'itérations ne descend pas en dessous du minimum
        if nombre_iterations <= nombre_iterations_min:
            nombre_iterations = nombre_iterations_min
    else:
        nombre_iterations = nombre_iterations + 1
        # S'assure que le nombre d'itérations ne dépasse pas le maximum autorisé
        if nombre_iterations > nombre_iterations_max:
            nombre_iterations = nombre_iterations_max
            # on re-dessine pas quand c'est max, car c'est long à dessiner
            return
    # Met à jour l'affichage du nombre d'itérations
    texte_iterations.config(text=nombre_iterations)
    # Redessine la fractale avec le nouveau nombre d'itérations
    dessine()

# Initialisation des variables nécessaires pour le bon fonctionnement de l'interface.
initialise_variables()

# Création d'un label pour indiquer les modes de génération disponibles.
texte_mode = Label(interface.donne_fenetre(),text="Modes de générations:",bg='lightgrey',font=('bold',15))
texte_mode.place(x=570,y=70)
# Création des boutons pour sélectionner les différents modes de génération.
bouton_mode_1 = Bouton(interface.donne_fenetre(), 570, 100, 4, "1", change_mode)
bouton_mode_2 = Bouton(interface.donne_fenetre(), 640, 100, 4, "2", change_mode)
bouton_mode_3 = Bouton(interface.donne_fenetre(), 710, 100, 4, "3", change_mode)

# Label indiquant le mode sélectionné. Initialisé sur "Récursif".
texte_mode_selectionne = Label(interface.donne_fenetre(),text="Récursif",bg='lightgrey',font=('bold',15))
texte_mode_selectionne.place(x=620,y=145)

# Label pour indiquer la gestion du nombre d'itérations.
texte_nombre_iterations = Label(interface.donne_fenetre(),text="Nombre d'iterations:",bg='lightgrey',font=('bold',15))
texte_nombre_iterations.place(x=570,y=190)

# Boutons pour diminuer ou augmenter le nombre d'itérations.
bouton_taille_moins = Bouton(interface.donne_fenetre(), 570, 220, 2, "-", change_taille)
bouton_taille_plus = Bouton(interface.donne_fenetre(), 700, 220, 2, "+", change_taille)

# Section pour sélectionner les différentes fractales disponibles.
texte_fractales = Label(interface.donne_fenetre(),text="Fractales",bg='lightgrey',font=('bold',15))
texte_fractales.place(x=570,y=270)

# Boutons pour choisir les différentes fractales.
bouton_fractale_sierpinsky = Bouton(interface.donne_fenetre(), 570, 300, 17, "Sierpinsky", change_fractale)
bouton_fractale_flocon_de_koch = Bouton(interface.donne_fenetre(), 570, 350, 17, "Flocon de Koch", change_fractale)
bouton_fractale_courbe_du_dragon = Bouton(interface.donne_fenetre(), 570, 400, 17, "Courbe du Dragon", change_fractale)
bouton_fractale_personalisee = Bouton(interface.donne_fenetre(), 570, 450, 17, "Personalisée", change_fractale, False)

# Création des champs de saisie et des labels associés pour les paramètres des fractales personnalisées.
texte_mot_depart = Label(interface.donne_fenetre(),text="Mot de départ:",bg='lightgrey')
# Champ de saisie pour le mot de départ.
entree_mot_depart = Entry()
# Label pour la règle A.
texte_regle_a = Label(interface.donne_fenetre(),text="Règle A:",bg='lightgrey')
# Champ de saisie pour la règle A.
entree_regle_a = Entry()
# Label pour la règle B.
texte_regle_b = Label(interface.donne_fenetre(),text="Règle B:",bg='lightgrey')
# Champ de saisie pour la règle B.
entree_regle_b = Entry()
# Label pour l'angle.
texte_angle = Label(interface.donne_fenetre(),text="Angle:",bg='lightgrey')
# Champ de saisie pour l'angle.
entree_angle = Entry()

# Bouton pour valider les paramètres d'une fractale personnalisée.
bouton_dessine_personalisee = Bouton(interface.donne_fenetre(), 590, 700, 10, "Valide", valide_personalisee, False)

# Initialisation des boutons par défaut :
# Sélectionne le mode 1 par défaut.
bouton_mode_1.selectionne()
# Cache le bouton pour la courbe du Dragon (peut-être non applicable dans certaines conditions).
bouton_fractale_courbe_du_dragon.cache()
# Sélectionne la fractale de Sierpinsky par défaut.
bouton_fractale_sierpinsky.selectionne()
# Dessine la fractale initiale (par défaut).
dessine()

# Lancement de la boucle principale de l'interface
interface.mainloop()