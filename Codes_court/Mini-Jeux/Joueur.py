import random
import Demineur_Class

class Joueur:
    def __init__(self, mode):
        self.mode = mode
        self.name = "Bot" if mode == "bot_mode" else "Humain"   

    def bot_alea(self, taille):
        x = random.randint(0, taille-1)
        y = random.randint(0, taille-1)
        return x, y

    def joueur_humain(self, map, taille):
        x = int(input("Entrez la coordonnée x (0-{}): ".format(taille-1)))
        y = int(input("Entrez la coordonnée y (0-{}): ".format(taille-1)))
        while map[x][y] != "?":
            print()
            print("Case déjà révélée, choisissez une autre.")
            print()
            x = int(input("Entrez la coordonnée x (0-{}): ".format(taille-1)))
            y = int(input("Entrez la coordonnée y (0-{}): ".format(taille-1)))
        return x, y
    
    def jouer(self, map, taille):
        if self.mode == "bot_mode":
            return self.bot_alea(taille)
        else:
            return self.joueur_humain(map, taille)
        

    def bot_parfait_triche(self, map, taille, mines):
        for i in range(taille):
            for j in range(taille):
                if map[i][j] == "?" and (i, j) not in mines:
                    return i, j
        return None
    

    def bot_parfait_non_triche(self, map, taille):
        if Demineur_Class.Demineur.numero_coup == 1:
            return self.bot_alea(taille)
        else:
            for i in range(taille):
                for j in range(taille):
                    if map[i][j] == "?" and (i, j) not in Demineur_Class.Demineur.mines:
                        return i, j
        return None