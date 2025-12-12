from ComputerCodierer import ComputerCodierer
from MenschCodierer import MenschCodierer
from superhirnspiel import SuperHirnSpiel
from MenschRater import MenschRater
from ComputerRater import ComputerRater
from Algorithmus import KonkreterAlgorithmus1

def main():
    print("SUPERHIRN")
    print("\nWelche Rolle wollen Sie?")
    print("1. Rater")
    print("2. Codierer")

    choice = input("Wähle (1 oder 2): ")

    if choice == "1":
        codierer = ComputerCodierer(farbe_anzahl=6)
        rater = MenschRater()
    elif choice == "2":
        codierer = MenschCodierer()
        algorithmus = KonkreterAlgorithmus1() #soll später vom user ausgewählt werden
        rater = ComputerRater(algorithmus)
    else:
        print("Ungültige Auswahl!")
        return

    spiel = SuperHirnSpiel(codierer, rater, 10)
    spiel.spielen()


if __name__ == "__main__":
    main()