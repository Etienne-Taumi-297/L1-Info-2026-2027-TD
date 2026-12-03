# -*- coding: utf-8 -*-
"""
Created on Mon Nov 23 08:05:45 2026

@author: txmay
"""

from jeu import BORNE_MAX, BORNE_MIN, ajuster, choisir_nombre, comparer, proposer


def test_choisir_nombre_dans_intervalle():
    for _ in range(100):
        nombre = choisir_nombre()
        assert BORNE_MIN <= nombre <= BORNE_MAX


def test_comparer_plus_grand():
    assert comparer(10, 50) == "plus grand"


def test_comparer_plus_petit():
    assert comparer(80, 50) == "plus petit"


def test_comparer_trouve():
    assert comparer(50, 50) == "trouve"


def test_proposer_au_milieu():
    assert proposer(1, 100) == 50


def test_ajuster_plus_grand():
    assert ajuster(1, 100, 50, "+") == (51, 100)


def test_ajuster_plus_petit():
    assert ajuster(1, 100, 50, "-") == (1, 49)


def test_ordinateur_trouve_nombre_secret():
    secret = 73
    minimum, maximum = BORNE_MIN, BORNE_MAX
    for _ in range(10):
        proposition = proposer(minimum, maximum)
        if proposition == secret:
            break
        reponse = "+" if proposition < secret else "-"
        minimum, maximum = ajuster(minimum, maximum, proposition, reponse)
    assert proposition == secret


if __name__ == "__main__":
    tests = [f for nom, f in list(globals().items()) if nom.startswith("test_")]
    for test in tests:
        test()
        print("OK  ", test.__name__)
    print("{len(tests)} tests réussis")

