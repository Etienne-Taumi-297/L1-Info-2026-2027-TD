def supprimer_doublons(valeurs):

    resultat = []
    for valeur in valeurs:

        if valeur not in resultat:
            resultat.append(valeur)
    return resultat


if __name__ == "__main__":
    print(supprimer_doublons([4, 2, 4, 1, 2, 7]))
    print(supprimer_doublons([5, 5, 5]))
    print(supprimer_doublons([]))