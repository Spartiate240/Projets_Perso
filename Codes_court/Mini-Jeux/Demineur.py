import random

taille_map = 5
nb_mines = 1

def crea_map(n,nb_mines):
    map = [["?" for i in range(n)] for j in range(n)]

    # Création des mines
    mines = []
    while (len(mines) < nb_mines):
        x , y = random.randint(0,n-1), random.randint(0,n-1)
        if (x,y) not in mines:
            mines.append((x,y))

    return map, mines

#Explicite
def affiche_map(map):
    for ligne in map:
        print(" ".join(ligne))



#Assez explicite
def verif_mine(x,y,mines):
    if (x,y) in mines:
        return True
    return False

#Aussi assez explicite
def compter_mines(x,y,mines):
    # Compter le nombre de mines adjacentes
    print("Comptage des mines adjacentes en" ,(x,y))
    nb_mines_adj = 0
    for i in range(-1,2):
        for j in range(-1,2):
            if (x+i,y+j) in mines:
                nb_mines_adj += 1
    map[x][y] = str(nb_mines_adj)


# Pour la fin de la partie
def afficher_mines(map,mines):
    for (x,y) in mines:
        map[x][y] = "X"


# Verifier si on clear d'autres cases
# On teste les cases à côté mais pas en diagonale
#Pas de soucis de tomber sur une mine, car chaque min est entourée de chiffres
def clear_toute(x,y,map,mines):
    if (x+1 < taille_map) and (map[x+1][y] == "?"):
        nb_mines = compter_mines(x+1,y,mines)
        if map[x+1][y] == "0":
            clear_toute(x+1,y,map,mines)
    if (x-1 >= 0) and (map[x-1][y] == "?"):
        nb_mines = compter_mines(x-1,y,mines)
        if map[x-1][y] == "0":
            clear_toute(x-1,y,map,mines)
    if (y+1 < taille_map) and (map[x][y+1] == "?"):
        nb_mines = compter_mines(x,y+1,mines)
        if map[x][y+1] == "0":
            clear_toute(x,y+1,map,mines)
    if (y-1 >= 0) and (map[x][y-1] == "?"):
        nb_mines = compter_mines(x,y-1,mines)
        if map[x][y-1] == "0":
            clear_toute(x,y-1,map,mines)
    
############## Test Jeu ##############


map, mines = crea_map(taille_map, nb_mines)
en_jeu = True
affiche_map(map)


while en_jeu:
    print("\nEntrez un nombre entre 0 et", taille_map-1)
    x = int(input("Entrez la coordonnée x : "))
    y = int(input("Entrez la coordonnée y : "))

    if verif_mine(x,y,mines):
        print("BOOM ! Vous avez perdu.")
        afficher_mines(map,mines)
        en_jeu = False
    else:
        nb_mines = compter_mines(x,y,mines)
        if map[x][y] == "0":
            clear_toute(x,y,map,mines)
    affiche_map(map)


