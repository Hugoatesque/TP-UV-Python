import unicodedata


def nettoyer_et_compter(texte: str) -> dict[str, int]:
    # Normalise les accents (ex: 'é' -> 'e') et passe en minuscules
    texte_normalise = unicodedata.normalize("NFD", texte.lower())
    texte_sans_accents = "".join(
        ch for ch in texte_normalise if unicodedata.category(ch) != "Mn"
    )

    frequences: dict[str, int] = {}
    for ch in texte_sans_accents:
        if "a" <= ch <= "z":
            frequences[ch] = frequences.get(ch, 0) + 1

    return frequences


def afficher_histogramme(
    texte: str,
    tri: str = "frequence",  # "frequence" ou "alphabetique"
    largeur_max: int = 40,
    caractere: str = "■",
) -> None:
    frequences = nettoyer_et_compter(texte)

    if not frequences:
        print("Aucune lettre trouvée dans le texte.")
        return

    if tri == "alphabetique":
        elements = sorted(frequences.items(), key=lambda item: item[0])
    else:
        # Tri par fréquence décroissante, puis ordre alphabétique à égalité
        elements = sorted(frequences.items(), key=lambda item: (-item[1], item[0]))

    max_freq = max(frequences.values())

    for lettre, freq in elements:
        # Largeur proportionnelle plafonnée à largeur_max
        longueur = max(1, round((freq / max_freq) * largeur_max))
        barre = caractere * longueur
        print(f"{lettre} {barre}")


if __name__ == "__main__":
    texte_exemple = (
        "Voici un exemple de texte un peu plus long afin d'observer "
        "la frequence d'apparition de chaque lettre dans l'histogramme."
    )

    print("--- Tri par fréquence ---")
    afficher_histogramme(texte_exemple, tri="frequence")

    print("\n--- Tri alphabétique ---")
    afficher_histogramme(texte_exemple, tri="alphabetique")