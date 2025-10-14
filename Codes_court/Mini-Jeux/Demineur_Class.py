import random
import Joueur


class Demineur:
    def __init__(self, taille=5, nb_mines=3):
        self.taille = taille
        self.nb_mines = nb_mines
        self.map = [["?" for _ in range(taille)] for _ in range(taille)]
        self.mines = self._placer_mines()
        self.en_cours = True
        self.numero_coup = 1 # Numéro du coup joué
        print("Bienvenue dans le jeu de Démineur !")
        print("Entrez le joueur, voici les coordonnées possibles:")
        print("Joueur humain: entrez votre pseudonyme")
        print("Bot: entrez 'bot_mode' ou mode = alea")
        mode = input("Choisissez le mode de jeu (humain/bot_mode): ").strip().lower()

        self.joueur = Joueur.Joueur(mode)


    def _placer_mines(self):
        mines = []
        while len(mines) < self.nb_mines:
            x, y = random.randint(0, self.taille-1), random.randint(0, self.taille-1)
            if (x, y) not in mines:
                mines.append((x, y))
        return mines

    # Affiche l'état du jeu
    def afficher(self):
        for ligne in self.map:
            print(" ".join(ligne))
        print()

    # Vérifie si (x,y) est une mine
    def _verif_mine(self, x, y):
        return (x, y) in self.mines

    # Compte le nombre de mines autour pour le chiffre
    def _compter_mines(self, x, y):
        nb_mines_adj = 0
        for i in range(-1, 2):
            for j in range(-1, 2):
                if (x+i, y+j) in self.mines:
                    nb_mines_adj += 1
        self.map[x][y] = str(nb_mines_adj)
        return nb_mines_adj

    # Dévoile les cases adjacentes si 0 mines
    def _clear_toute(self, x, y):
        directions = [(1,0), (-1,0), (0,1), (0,-1)]
        for dx, dy in directions:
            nx, ny = x+dx, y+dy
            if 0 <= nx < self.taille and 0 <= ny < self.taille and self.map[nx][ny] == "?":
                nb_mines = self._compter_mines(nx, ny)
                if self.map[nx][ny] == "0":
                    self._clear_toute(nx, ny)

    # Jouer un coup
    def jouer(self,x,y):
        if self._verif_mine(x, y):
            print(" BOOM ! Tu as Perdu")
            self.en_cours = False
        else:
            nb_mines = self._compter_mines(x, y)
            if self.map[x][y] == "0":
                self._clear_toute(x, y)
            if not self.est_non_fini():
                print("Victoire !")
                self.en_cours = False
            return True

    # Affiche toutes les mines (fin de partie)
    def _afficher_mines(self):
        for (x, y) in self.mines:
            self.map[x][y] = "X"
        self.afficher()

    # Vérifie si le jeu est fini (toutes les cases sûres découvertes)
    def est_non_fini(self):
        for i in range(self.taille):
            for j in range(self.taille):
                if self.map[i][j] == "?" and (i, j) not in self.mines:
                    self.en_cours = True
        return self.en_cours


    def jeu(self):
        while self.en_cours:
            self.afficher()
            print("joue ton coup n° :", self.numero_coup)
            x, y = self.joueur.jouer(self.map, self.taille)
            self.jouer(x, y)
        print("Voici les mines:")
        self._afficher_mines()

jeu = Demineur(taille=5, nb_mines=3)
jeu.jeu()
