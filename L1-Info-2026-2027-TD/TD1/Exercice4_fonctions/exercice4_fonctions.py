SEUIL_VALIDATION = 10


def calculer_moyenne(notes):

    if len(notes) == 0:
        return None
    somme = 0
    for note in notes:
        somme = somme + note
    return somme / len(notes)


def est_valide(moyenne):

    if moyenne is None:
        return False
    return moyenne >= SEUIL_VALIDATION


def afficher_bilan(nom, notes):

    moyenne = calculer_moyenne(notes)
    if moyenne is None:
        print(nom, ": aucune note")
        return
    print(nom, ":", moyenne, "/20")
    if est_valide(moyenne):
        print("Validation")
    else:
        print("À retravailler")


if __name__ == "__main__":
    afficher_bilan("Moana", [12, 8, 16])
    afficher_bilan("Noa", [7, 9, 8])
    afficher_bilan("Hina", [])
