def recherche_dichotomique(tableau: list[int], cible: int, afficher_etapes: bool = True) -> int:
    tab = sorted(tableau)

    gauche = 0
    droite = len(tab) - 1

    if afficher_etapes:
        print("Début recherche dichotomique")

    while gauche <= droite:
        milieu = (gauche + droite) // 2

        if afficher_etapes:
            ligne = "  ".join(
                f"[{val}]" if idx == milieu else f"{val}"
                for idx, val in enumerate(tab)
            )
            print(ligne)

        if tab[milieu] == cible:
            if afficher_etapes:
                print(f"index trouvé : {milieu}")
            return milieu
        elif tab[milieu] < cible:
            gauche = milieu + 1
        else:
            droite = milieu - 1

    if afficher_etapes:
        print("index trouvé : -1 (non trouvé)")
    return -1


if __name__ == "__main__":
    donnees = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
    valeur_a_chercher = 13
    recherche_dichotomique(donnees, valeur_a_chercher)