from Farbcode import Farbcode
from Rater import Rater
from RueckmeldungCode import RueckmeldungCode
from Farbe import Farbe


class MenschRater(Rater):
    versuche = []

    def code_herausfinden(self, rueckmeldung: RueckmeldungCode) -> Farbcode:
        if rueckmeldung:
            print(f"Rueckmeldung ist {rueckmeldung}!")
        code = []
        for i in range(4):
            while True:
                try:
                    num = int(input(f"Farbe {i + 1}: "))
                    if 1 <= num <= 8:
                        farbe = list(Farbe)[num - 1]
                        code.append(farbe)
                        break
                    else:
                        print("Zahl muss zwischen 1 und 8 sein!")
                except ValueError:
                    print("Bitte Zahl eingeben!")

        self.versuche = Farbcode(*code)
        print("Versuch gespeichert!")
        return Farbcode(*code)
