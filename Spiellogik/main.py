from ComputerCodierer import ComputerCodierer
from MenschCodierer import MenschCodierer
from Spiel import SuperHirn, SuperSuperHirn
from MenschRater import MenschRater
from Spiellogik.Spiel import SuperHirn


def main():
    print("SUPERHIRN")
    print("\nWelchen Spielmodus wollen Sie?")
    print("1. SuperHirn")
    print("2. SuperSuperHirn")

    spiel_choice = input("Wähle (1 oder 2): ")

    print("\nWelche Rolle wollen Sie?")
    print("1. Rater")
    print("2. Codierer")

    rolle_choice = input("Wähle (1 oder 2): ")

    if spiel_choice == "1":
        params = {"steck": 4, "farben": 6, "versuche": 10, "name": "SuperHirn"}
    else:
        params = {"steck": 5, "farben": 8, "versuche": 10, "name": "SuperSuperHirn"}

    if rolle_choice == "1":
        codierer = ComputerCodierer(steck_plaetze=params["steck"], farbe_anzahl=params["farben"])
        rater = MenschRater(steck_plaetze=params["steck"], farbe_anzahl=params["farben"])
    else:
        codierer = MenschCodierer(steck_plaetze=params["steck"], farbe_anzahl=params["farben"])
        rater = MenschRater(steck_plaetze=params["steck"], farbe_anzahl=params["farben"])

    if spiel_choice == "1":
        spiel = SuperHirn(codierer, rater, params["versuche"])
    else:
        spiel = SuperSuperHirn(codierer, rater, params["versuche"])

    spiel.spielen()


if __name__ == "__main__":
    main()