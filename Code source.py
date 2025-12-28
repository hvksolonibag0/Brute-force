import itertools
import string


mdp = "wsh"

caracteres_possibles = string.ascii_lowercase  

longueur_max = 8

trouve = False
essais = 0

for longueur in range(1, longueur_max + 1):

    for combinaison in itertools.product(caracteres_possibles, repeat=longueur):
        mot_test = ''.join(combinaison)
        essais += 1
        print(f"Essai {essais} : {mot_test}")
        
        if mot_test == mdp:
            print(f"✅ Mot de passe trouvé : {mot_test} en {essais} essais")
            trouve = True
            break
    if trouve:
        break