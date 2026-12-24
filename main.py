"""Module principal de TM_Solo"""

# Budget et NT de départ
budget = 195
nt = 14

# Paramètres initiaux de Mars
temperature = -30
ocean = 0
oxygene = 0

# Boucle de jeu sur les 14 générations
for i in range(14):
    print(f"\nGénération {i+1} : {budget} M, {nt} NT")

    # Projet standard : Astéroïde
    while budget >= 14 and temperature < 6:
        budget -= 14
        temperature += 2
        nt += 1
        print(f"Température : {temperature}°C, {budget} M, {nt} NT")

        # Bonus océan à 0°C
        if temperature == 0:
            ocean += 1
            nt += 1
            print(f"0°C => Océans : {ocean}, {budget} M, {nt} NT")

    # Projet standard : Aquifère
    while budget >= 18 and ocean < 9:
        budget -= 18
        ocean += 1
        nt += 1
        print(f"Océans : {ocean}, {budget} M, {nt} NT")

    # Projet standard : Forêt
    while budget >= 23 and oxygene < 14:
        budget -= 23
        oxygene += 1
        nt += 1
        print(f"Oxygène : {oxygene}%, {budget} M, {nt} NT")

        # Bonus température à 7% d'oxygène
        if oxygene == 7:
            temperature += 2
            nt += 1
            print(f"7% O2 => Température : {temperature}°C, {budget} M, {nt} NT")

    # Phase de production
    budget += nt

# Bilan de la partie
print(f"\nBilan de la partie : {nt} NT, {temperature}°C, {ocean} océans, {oxygene}% O2")
