import io
from contextlib import redirect_stdout

from exercice4_fonctions import afficher_bilan, calculer_moyenne, est_valide


def capturer_bilan(nom, notes):
    sortie = io.StringIO()
    with redirect_stdout(sortie):
        afficher_bilan(nom, notes)
    return sortie.getvalue()


def test_moyenne_moana():
    assert calculer_moyenne([12, 8, 16]) == 12.0


def test_moyenne_noa():
    assert calculer_moyenne([7, 9, 8]) == 8.0


def test_moyenne_liste_vide():
    assert calculer_moyenne([]) is None


def test_moyenne_ne_modifie_pas_la_liste():
    notes = [12, 8, 16]
    calculer_moyenne(notes)
    assert notes == [12, 8, 16]


def test_est_valide_au_seuil():
    assert est_valide(10) is True


def test_est_valide_juste_avant_le_seuil():
    assert est_valide(9.99) is False


def test_est_valide_none():
    assert est_valide(None) is False


def test_bilan_moana():
    assert capturer_bilan("Moana", [12, 8, 16]) == "Moana : 12.0 /20\nValidation\n"


def test_bilan_noa():
    assert capturer_bilan("Noa", [7, 9, 8]) == "Noa : 8.0 /20\nÀ retravailler\n"


def test_bilan_hina():
    assert capturer_bilan("Hina", []) == "Hina : aucune note\n"


def test_global():
    test_moyenne_moana()
    test_moyenne_noa()
    test_moyenne_liste_vide()
    test_moyenne_ne_modifie_pas_la_liste()
    test_est_valide_au_seuil()
    test_est_valide_juste_avant_le_seuil()
    test_est_valide_none()
    test_bilan_moana()
    test_bilan_noa()
    test_bilan_hina()
    print("Tous les tests sont passés.")


if __name__ == "__main__":
    test_global()
