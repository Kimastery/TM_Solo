"""Module de la classe Partie"""

import json


class Partie:
    """Déroulement d'une partie solo de Terraforming Mars"""

    def __init__(self):
        """Initialisation de la classe Partie"""

        # Cases visées pour les océans et les forêts
        self.cases_oceans = [
            (4, 6), (4, 8), (4, 10), (5, 11), (5, 13), (5, 15), (3, 15), (1, 13), (0, 12)
        ]
        self.cases_forets = [
            (3, 5), (3, 7), (3, 9), (3, 11), (4, 12), (4, 14), (4, 16),
            (2, 12), (2, 14), (1, 11), (1, 9), (3, 3), (4, 2), (5, 3),
            (5, 5), (5, 7), (5, 9), (4, 0),
        ]

        # Plateau
        with open("plateau_depart.json", "r", encoding="utf-8") as fichier:
            self.plateau = json.load(fichier)

        # Ressources et production
        self.nt = 14
        self.ressources = {
            "argent": 118,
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
        self.forets = 0
        self.oceans = 0

    def jouer(self):
        """Déroulement de la partie"""

        # Boucle de jeu sur les 14 générations
        for i in range(14):
            print(f"\nGénération {i+1} : {self.ressources["argent"]} M, {self.nt} NT")

            # Phase d'action
            while self.jouer_action():
                pass

            # Phase de production
            self.ressources["argent"] += self.nt
            self.ressources["chaleur"] += self.ressources["energie"]
            self.ressources["energie"] = 0
            for ressource in self.ressources:
                self.ressources[ressource] += self.production[ressource]

        # Dernière conversion de plantes
        print(f"\nDernières forêts : {self.ressources["argent"]} M, {self.nt} NT")
        while self.ressources["plante"] >= 8 and self.cases_forets != []:
            self.ressources["plante"] -= 8
            coordonnees = self.cases_forets.pop(0)
            self.placer_tuile("foret", coordonnees, hausse_oxygene=False)

        # Calcul du score final et bilan de la partie
        score_final = self.nt + self.forets
        partie_gagnee = self.temperature == 8 and self.oxygene == 14 and self.oceans == 9
        print(f"\nBilan de la partie : {self.nt} NT, {self.temperature}°C, {9 - len(self.cases_oceans)} océans, {self.oxygene}% O2")
        print(f"Score final : {score_final}, partie gagnée : {partie_gagnee}")

    def jouer_action(self) -> bool:
        """Réalisation de la première action possible par ordre de priorité, renvoie False si aucune ne l'est"""

        # Dernier cran de température réservé au bonus à 8% d'oxygène
        temperature_max = 8 if self.oxygene >= 8 else 6

        # Conversion de plantes en forêt
        if self.ressources["plante"] >= 8 and self.oxygene < 14:
            self.ressources["plante"] -= 8
            self.placer_tuile("foret", self.cases_forets.pop(0))

        # Conversion de chaleur en température
        elif self.ressources["chaleur"] >= 8 and self.temperature < temperature_max:
            self.ressources["chaleur"] -= 8
            self.augmenter_temperature(1)

        # Projet standard : Astéroïde
        elif self.ressources["argent"] >= 14 and self.temperature < temperature_max:
            self.ressources["argent"] -= 14
            self.augmenter_temperature(1)

        # Projet standard : Aquifère
        elif self.ressources["argent"] >= 18 and self.cases_oceans != []:
            self.ressources["argent"] -= 18
            self.placer_tuile("ocean", self.cases_oceans.pop(0))

        # Projet standard : Forêt
        elif self.ressources["argent"] >= 23 and self.oxygene < 14:
            self.ressources["argent"] -= 23
            self.placer_tuile("foret", self.cases_forets.pop(0))

        else:
            return False
        return True

    def augmenter_temperature(self, nb_crans: int):
        """Augmentation de la température"""
        for _ in range(nb_crans):
            if self.temperature >= 8:
                return
            self.temperature += 2
            self.nt += 1
            print(f"Température : {self.temperature}°C, {self.ressources["argent"]} M, {self.nt} NT")

            # Bonus production de chaleur à -24°C et -20°C
            if self.temperature in (-24, -20):
                self.production["chaleur"] += 1

            # Bonus océan à 0°C
            if self.temperature == 0 and self.cases_oceans != []:
                print("0°C =>", end=" ")
                coordonnees = self.cases_oceans.pop(0)
                self.placer_tuile("ocean", coordonnees)

    def placer_tuile(self, type_tuile: str, coordonnees: tuple[int, int], hausse_oxygene: bool = True):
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
            if 0 <= i_adjacent < 9 and 0 <= j_adjacent < 17 and self.plateau[i_adjacent][j_adjacent] == "ocean":
                self.ressources["argent"] += 2

        # Bonus de nt et affichages
        if type_tuile == "ocean":
            self.oceans += 1
            self.nt += 1
            print(f"Océans : {9 - len(self.cases_oceans)}, {self.ressources["argent"]} M, {self.nt} NT")
        elif type_tuile == "foret":
            self.forets += 1

            # Placement d'une forêt avant 14% d'oxygène atteint
            if hausse_oxygene and self.oxygene < 14:
                self.oxygene += 1
                self.nt += 1
                print(f"Oxygène : {self.oxygene}%, {self.ressources["argent"]} M, {self.nt} NT")

                # Bonus température à 8% d'oxygène
                if self.oxygene == 8:
                    print("8% O2 =>", end=" ")
                    self.augmenter_temperature(1)
            else: # Placement de forêt après 14% d'oxygène atteint
                print(f"Forêts : {self.forets}, {self.ressources["argent"]} M, {self.nt} NT")
