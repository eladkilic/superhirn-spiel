from Codierer import Codierer
from Farbcode import Farbcode
from Farbe import Farbe
from RueckmeldungCode import RueckmeldungCode
from Farbcode import Farbcode


class MenschCodierer(Codierer):

    def __init__(self, steck_plaetze=4, farbe_anzahl=6):
        super().__init__()
        self.steck_plaetze = steck_plaetze
        self.farbe_anzahl = farbe_anzahl
        self.geheim_code = None


    def lege_geheim_code_fest(self) -> Farbcode:
        code = []
        for i in range(self.steck_plaetze):
            while True:
                try:
                    num = int(input(f"Farbe {i + 1}: "))
                    if 1 <= num <= self.farbe_anzahl:
                        farbe = list(Farbe)[num - 1]  # Umwandlung Nummer -> Farbe
                        code.append(farbe)
                        break
                    else:
                        print(f"Zahl muss zwischen 1 und {self.farbe_anzahl} sein!")
                except ValueError:
                    print("Bitte Zahl eingeben!")

        self.geheim_code = Farbcode(*code)
        print("Geheimcode gespeichert!")
        print(f"Code: {self.geheim_code}")
        return self.geheim_code

    def bewerte_rater_versuch(self, versuch: Farbcode) -> RueckmeldungCode:
        print(f"Geheimcode: {self.geheim_code}")
        print(f"\nRateversuch: {versuch}")

        while True:
            try:
                schwarz_anz = int(input(f"Wie viele schwarze Pins(0-{self.steck_plaetze}): "))
                if 0 <= schwarz_anz <= self.steck_plaetze:
                    break
            except ValueError:
                print("Bitte Zahl eingeben!")
        while  True:
            try:
                weiss_anz = int(input(f"Wie viele weisse Pins(0-{self.steck_plaetze}): "))
                if 0 <= weiss_anz <= self.steck_plaetze:
                    if schwarz_anz + weiss_anz <= self.steck_plaetze:
                        break
                    print(f"insgesamt stiftanzahl {schwarz_anz + weiss_anz} ist mehr als 4!")
            except ValueError:
                print("Bitte Zahl eingeben!")

        return RueckmeldungCode(schwarz_anz, weiss_anz, self.steck_plaetze)