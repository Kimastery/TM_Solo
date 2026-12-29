"""Module de la classe Partie"""

import json


class Partie:
    """Déroulement d'une partie solo de Terraforming Mars"""

    def __init__(self):
        """Initialisation de la classe Partie"""

        # Cases visées pour les océans
        self.cases_oceans = [(4, 6), (4, 8), (4, 10), (5, 11), (5, 13), (5, 15), (3, 15), (1, 13), (0, 12)]
        
        # Plateau
        with open("plateau_depart.json", "r", encoding="utf-8") as fichier:
            self.plateau = json.load(fichier)

        # Ressources et production
        self.nt = 14
        self.ressources = {
            "argent": 183,
            "acier": 0,
            "titane": 0,
            "plante": 0,
            "energie": 0,
            "chaleur": 0,
            "carte": 0,
        }
        self.production = {
            "argent": 0,
            "acier": 0,
            "titane": 0,
            "plante": 0,
            "energie": 0,
            "chaleur": 0,
            "carte": 0,
        }

        # Paramètres initiaux de Mars
        self.temperature = -30
        self.oxygene = 0

    def jouer(self):
        """Déroulement de la partie"""

        # Boucle de jeu sur les 14 générations
        for i in range(14):
            print(f"\nGénération {i+1} : {self.ressources["argent"]} M, {self.nt} NT")

            # Conversion de plantes en forêt
            while self.ressources["plante"] >= 8 and self.oxygene < 14:
                self.ressources["plante"] -= 8
                self.augmenter_parametre("oxygene", 1)

                # Bonus température à 8% d'oxygène
                if self.oxygene == 8:
                    print("8% O2 =>", end=" ")
                    self.augmenter_parametre("temperature", 1)

            # Conversion de chaleur en température
            while self.ressources["chaleur"] >= 8 and self.temperature < 6:
                self.ressources["chaleur"] -= 8
                self.augmenter_parametre("temperature", 1)

                # Bonus production de chaleur à -24°C et -20°C
                if self.temperature in (-24, -20):
                    self.production["chaleur"] += 1

                # Bonus océan à 0°C
                if self.temperature == 0:
                    print("0°C =>", end=" ")
                    self.augmenter_parametre("ocean", 1)

            # Projet standard : Astéroïde
            while self.ressources["argent"] >= 14 and self.temperature < 6:
                self.ressources["argent"] -= 14
                self.augmenter_parametre("temperature", 1)

                # Bonus production de chaleur à -24°C et -20°C
                if self.temperature in (-24, -20):
                    self.production["chaleur"] += 1

                # Bonus océan à 0°C
                if self.temperature == 0:
                    print("0°C =>", end=" ")
                    self.augmenter_parametre("ocean", 1)

            # Projet standard : Aquifère
            while self.ressources["argent"] >= 18 and self.cases_oceans != []:
                self.ressources["argent"] -= 18
                self.augmenter_parametre("ocean", 1)

            # Projet standard : Forêt
            while self.ressources["argent"] >= 23 and self.oxygene < 14:
                self.ressources["argent"] -= 23
                self.augmenter_parametre("foret", 1)

                # Bonus température à 8% d'oxygène
                if self.oxygene == 8:
                    print("8% O2 =>", end=" ")
                    self.augmenter_parametre("temperature", 1)

            # Phase de production
            self.ressources["argent"] += self.nt
            self.ressources["chaleur"] += self.ressources["energie"]
            self.ressources["energie"] = 0
            for ressource in self.ressources:
                self.ressources[ressource] += self.production[ressource]

        # Bilan de la partie
        print(f"\nBilan de la partie : {self.nt} NT, {self.temperature}°C, {9 - len(self.cases_oceans)} océans, {self.oxygene}% O2")

    def augmenter_parametre(self, parametre: str, nb_crans: int):
        """Augmentation d'un des trois paramètres"""
        for _ in range(nb_crans):
            if parametre == "temperature":
                self.temperature += 2
                print(f"Température : {self.temperature}°C, {self.ressources["argent"]} M, {self.nt} NT")
            elif parametre == "ocean":
                coordonnees = self.cases_oceans.pop(0)
                self.placer_tuile("OCEAN", coordonnees)
                print(f"Océans : {9 - len(self.cases_oceans)}, {self.ressources["argent"]} M, {self.nt} self.nt")
            elif parametre == "foret":
                self.oxygene += 1
                print(f"Oxygène : {self.oxygene}%, {self.ressources["argent"]} M, {self.nt} NT")
            self.nt += 1

    def placer_tuile(self, type_tuile: str, coordonnees: tuple[int, int]):
        """Placement d'une tuile sur le plateau"""

        i_tuile, j_tuile = coordonnees

        # Récupération du bonus de placement
        liste_bonus = self.plateau[i_tuile][j_tuile].split(", ")
        if liste_bonus != ['']:
            for bonus in liste_bonus:
                nombre_bonus, type_bonus = bonus.split(" ")
                self.ressources[type_bonus] += int(nombre_bonus)

        # Positionnement sur le plateau
        self.plateau[i_tuile][j_tuile] = type_tuile

        # Bonus d'adjacence océanique
        deltas_adjacents = [(-1, -1), (-1, 1), (0, -2), (0, 2), (1, -1), (1, 1)]
        cases_adjacentes = [(i_tuile + i_delta, j_tuile + j_delta) for (i_delta, j_delta) in deltas_adjacents]
        for (i_adjacent, j_adjacent) in cases_adjacentes:
            if 0 <= i_adjacent < 9 and 0 <= j_adjacent < 17 and self.plateau[i_adjacent][j_adjacent] == "OCEAN":
                self.ressources["argent"] += 2
