from exercice2_doublons import supprimer_doublons


def test_avec_doublons():
    assert supprimer_doublons([4, 2, 4, 1, 2, 7]) == [4, 2, 1, 7]


def test_sans_doublon():
    assert supprimer_doublons([4, 2, 1]) == [4, 2, 1]


def test_valeurs_identiques():
    assert supprimer_doublons([5, 5, 5]) == [5]


def test_une_seule_valeur():
    assert supprimer_doublons([8]) == [8]


def test_liste_vide():
    assert supprimer_doublons([]) == []


def test_zero_et_negatifs():
    assert supprimer_doublons([0, -2, 0, -2, 3]) == [0, -2, 3]


def test_entree_inchangee():
    valeurs = [4, 2, 4, 1, 2, 7]
    supprimer_doublons(valeurs)
    assert valeurs == [4, 2, 4, 1, 2, 7]


def test_ajout_dans_resultat_sans_effet_sur_entree():
    valeurs = [4, 2, 4, 1, 2, 7]
    resultat = supprimer_doublons(valeurs)
    resultat.append(99)
    assert valeurs == [4, 2, 4, 1, 2, 7]
    assert resultat is not valeurs


def test_global():
    test_avec_doublons()
    test_sans_doublon()
    test_valeurs_identiques()
    test_une_seule_valeur()
    test_liste_vide()
    test_zero_et_negatifs()
    test_entree_inchangee()
    test_ajout_dans_resultat_sans_effet_sur_entree()
    print("Tous les tests sont passés.")


if __name__ == "__main__":
    test_global()
