FRAIS_LIVRAISON_STANDARD = 500
SEUIL_LIVRAISON_OFFERTE = 5000
SUPPLEMENT_EXPRESS = 1000


def calculer_total(montant_achats, livraison_express):

    frais_livraison = FRAIS_LIVRAISON_STANDARD
    if montant_achats >= SEUIL_LIVRAISON_OFFERTE:
        frais_livraison = 0

    if livraison_express:
        frais_livraison += SUPPLEMENT_EXPRESS

    return montant_achats + frais_livraison


if __name__ == "__main__":
    print(calculer_total(4500, False))
