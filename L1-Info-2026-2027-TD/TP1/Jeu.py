# -*- coding: utf-8 -*-
"""
Created on Thu Nov 26 08:29:48 2026

@author: txmay
"""

import random

BORNE_MIN = 1
BORNE_MAX = 100


def choisir_nombre(minimum=BORNE_MIN, maximum=BORNE_MAX):
    return random.randint(minimum, maximum)


def comparer(proposition, secret):
    if proposition < secret:
        return "plus grand"
    if proposition > secret:
        return "plus petit"
    return "trouve"


def proposer(minimum, maximum):
    return (minimum + maximum) // 2


def ajuster(minimum, maximum, proposition, reponse):
    if reponse == "+":
        return proposition + 1, maximum
    if reponse == "-":
        return minimum, proposition - 1
    return minimum, maximum


def jouer():
    secret = choisir_nombre()
    essais = 0
    while True:
        proposition = int(input("Choisis ton nombre : "))
        essais = essais + 1
        resultat = comparer(proposition, secret)
        if resultat == "trouve":
            print("Bravo ! Trouvé en", essais, "essais.")
            break
        print(resultat.capitalize())


def jouer_ordinateur():
    print("Pense à un nombre entre", BORNE_MIN, "et", BORNE_MAX, ", je vais le deviner.")
    minimum, maximum = BORNE_MIN, BORNE_MAX
    essais = 0
    while minimum <= maximum:
        proposition = proposer(minimum, maximum)
        essais = essais + 1
        reponse = input("Je propose " + str(proposition) + " (+ plus grand, - plus petit, = trouvé) : ")
        if reponse == "=":
            print("J'ai trouvé en", essais, "essais !")
            return
        minimum, maximum = ajuster(minimum, maximum, proposition, reponse)
    print("Tu as triché, il n'y a plus de nombre possible !", essais, "essais")


if __name__ == "__main__":
    choix = input("1 = tu devines, 2 = l'ordinateur devine : ")
    if choix == "2":
        jouer_ordinateur()
    else:
        jouer()