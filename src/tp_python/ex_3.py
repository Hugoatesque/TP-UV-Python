from itertools import permutations
from random import random


n = random.randint(4, 8)

solution = None

plateaux = list(permutations(range(n)))

random.shuffle(plateaux)

for dames in plateaux:
    ok = True

    for ligne1 in range(n):
        for ligne2 in range(ligne1 + 1, n):
            # Si elles sont sur la même diagonale -> danger
            if abs(dames[ligne1] - dames[ligne2]) == ligne2 - ligne1:
                ok = False

    if ok:
        solution = dames
        break

if solution is None:
    print("Pas de solution pour", n, "dames")
else:
    print("Voici une solution pour", n, "dames :")
    for ligne in range(n):
        texte = ""
        for colonne in range(n):
            if solution[ligne] == colonne:
                texte = texte + "Q "
            else:
                texte = texte + ". "
        print(texte)