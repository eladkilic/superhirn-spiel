from ComputerCodierer import ComputerCodierer
from MenschCodierer import MenschCodierer
from Spiel import SuperHirn
from MenschRater import MenschRater
from ComputerRater import ComputerRater
from Algorithmus import KnuthAlgorithmus, SimplerAlgorithmus
from Anleitung import Anleitung
from Sprache import Deutsch


def main():
    anleitung = Anleitung("")
    sprache = Deutsch()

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
    elif rolle_choice == "2":
        codierer = ComputerCodierer(steck_plaetze=params["steck"], farbe_anzahl=params["farben"])
        simpler_algo = SimplerAlgorithmus()
        knuthalgorithmus = KnuthAlgorithmus() #soll später vom user ausgewählt werden
        rater = ComputerRater(simpler_algo)
    else:
        print("Ungültige Auswahl!")
        return

    spiel = SuperHirn(4, 6, codierer, rater, anleitung, sprache)
    spiel.spielen()


if __name__ == "__main__":
    main()