from random import randint

nb = randint(1, 100)

guess = 0

while guess != nb:
    guess = int(input("Choisir un chiffre entre 1 et 100: "))
    if guess < nb-50:
        print("Glacial poto fais un effort pitié")
    elif guess < nb-20:
        print("Froid t'es encore trop loin chef")
    elif guess < nb-10:
        print("Tiède t'es pas loin là, un peu ")
    elif guess < nb-5:
        print("Un peu plus et tu l'as")
    elif guess > nb+5:
        print("Un peu moins et tu l'as")
    elif guess > nb+10:
        print("Tiède t'es pas loin là")
    elif guess > nb+20:
        print("Froid t'es encore trop loin chef")
    elif guess > nb+50:
        print("Glacial poto fais un effort pitié")
    else:
        print("Tié un tigre c'était ça")
        break
