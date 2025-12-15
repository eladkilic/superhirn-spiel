from Farbcode import Farbcode
from Rater import Rater
from RueckmeldungCode import RueckmeldungCode
from Farbe import Farbe


class MenschRater(Rater):
    def __init__(self, steck_plaetze=4, farbe_anzahl=6):
        self.steck_plaetze = steck_plaetze
        self.farbe_anzahl = farbe_anzahl
        self.versuche = []

    def code_herausfinden(self, rueckmeldung: RueckmeldungCode) -> Farbcode:
        if rueckmeldung:
            print(f"Rueckmeldung ist {rueckmeldung}!")
        code = []
        for i in range(self.steck_plaetze):
            while True:
                try:
                    num = int(input(f"Farbe {i + 1}: "))
                    if 1 <= num <= self.farbe_anzahl:
                        farbe = list(Farbe)[num - 1]
                        code.append(farbe)
                        break
                    else:
                        if self.farbe_anzahl == 6:
                            print("Zahl muss zwischen 1 und 6 sein!")
                        else:
                            print("Zahl muss zwischen 1 und 8 sein!")
                except ValueError:
                    print("Bitte Zahl eingeben!")

        self.versuche = Farbcode(*code)
        print("Versuch gespeichert!")
        return Farbcode(*code)
