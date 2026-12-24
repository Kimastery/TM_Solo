"""Module de la classe Partie"""

class Partie:
    """Déroulement d'une partie solo de Terraforming Mars"""

    def __init__(self):
        """Initialisation de la classe Partie"""

        # Budget et NT de départ
        self.budget = 195
        self.nt = 14

        # Paramètres initiaux de Mars
        self.temperature = -30
        self.ocean = 0
        self.oxygene = 0

    def jouer(self):
        """Déroulement de la partie"""

        # Boucle de jeu sur les 14 générations
        for i in range(14):
            print(f"\nGénération {i+1} : {self.budget} M, {self.nt} NT")

            # Projet standard : Astéroïde
            while self.budget >= 14 and self.temperature < 6:
                self.budget -= 14
                self.augmenter_parametre("temperature", 1)

                # Bonus océan à 0°C
                if self.temperature == 0:
                    print("0°C =>", end=" ")
                    self.augmenter_parametre("ocean", 1)

            # Projet standard : Aquifère
            while self.budget >= 18 and self.ocean < 9:
                self.budget -= 18
                self.augmenter_parametre("ocean", 1)

            # Projet standard : Forêt
            while self.budget >= 23 and self.oxygene < 14:
                self.budget -= 23
                self.augmenter_parametre("foret", 1)

                # Bonus température à 7% d'oxygène
                if self.oxygene == 7:
                    print("7% O2 =>", end=" ")
                    self.augmenter_parametre("temperature", 1)

            # Phase de production
            self.budget += self.nt

        # Bilan de la partie
        print(f"\nBilan de la partie : {self.nt} NT, {self.temperature}°C, {self.ocean} océans, {self.oxygene}% O2")

    def augmenter_parametre(self, parametre: str, nb_crans: int):
        """Augmentation d'un des trois paramètres"""
        for _ in range(nb_crans):
            if parametre == "temperature":
                self.temperature += 2
                print(f"Température : {self.temperature}°C, {self.budget} M, {self.nt} NT")
            elif parametre == "ocean":
                self.ocean += 1
                print(f"Océans : {self.ocean}, {self.budget} M, {self.nt} self.nt")
            elif parametre == "foret":
                self.oxygene += 1
                print(f"Oxygène : {self.oxygene}%, {self.budget} M, {self.nt} NT")
            self.nt += 1
