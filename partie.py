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
                self.temperature += 2
                self.nt += 1
                print(f"Température : {self.temperature}°C, {self.budget} M, {self.nt} NT")

                # Bonus océan à 0°C
                if self.temperature == 0:
                    self.ocean += 1
                    self.nt += 1
                    print(f"0°C => Océans : {self.ocean}, {self.budget} M, {self.nt} NT")

            # Projet standard : Aquifère
            while self.budget >= 18 and self.ocean < 9:
                self.budget -= 18
                self.ocean += 1
                self.nt += 1
                print(f"Océans : {self.ocean}, {self.budget} M, {self.nt} self.nt")

            # Projet standard : Forêt
            while self.budget >= 23 and self.oxygene < 14:
                self.budget -= 23
                self.oxygene += 1
                self.nt += 1
                print(f"Oxygène : {self.oxygene}%, {self.budget} M, {self.nt} NT")

                # Bonus température à 7% d'oxygène
                if self.oxygene == 7:
                    self.temperature += 2
                    self.nt += 1
                    print(f"7% O2 => Température : {self.temperature}°C, {self.budget} M, {self.nt} NT")

            # Phase de production
            self.budget += self.nt

        # Bilan de la partie
        print(f"\nBilan de la partie : {self.nt} NT, {self.temperature}°C, {self.ocean} océans, {self.oxygene}% O2")
