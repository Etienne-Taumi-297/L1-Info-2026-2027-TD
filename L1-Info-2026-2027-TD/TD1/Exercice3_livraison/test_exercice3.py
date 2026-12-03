from exercice3_commentaires import calculer_total


def test_4500_standard():
    assert calculer_total(4500, False) == 5000


def test_juste_avant_le_seuil():
    assert calculer_total(4999, False) == 5499


def test_exactement_au_seuil():
    assert calculer_total(5000, False) == 5000


def test_au_dessus_du_seuil():
    assert calculer_total(6000, False) == 6000


def test_4500_express():
    assert calculer_total(4500, True) == 6000


def test_seuil_express():
    assert calculer_total(5000, True) == 6000


def test_zero_achat():
    assert calculer_total(0, False) == 500


def test_au_dessus_du_seuil_express():
    assert calculer_total(6000, True) == 7000


def test_global():
    test_4500_standard()
    test_juste_avant_le_seuil()
    test_exactement_au_seuil()
    test_au_dessus_du_seuil()
    test_4500_express()
    test_seuil_express()
    test_zero_achat()
    test_au_dessus_du_seuil_express()
    print("Tous les tests sont passés.")


if __name__ == "__main__":
    test_global()
