from Codierer import Codierer
from Farbcode import Farbcode
from Farbe import Farbe
from RueckmeldungCode import RueckmeldungCode
from Farbcode import Farbcode


class MenschCodierer(Codierer):

    def lege_geheim_code_fest(self) -> Farbcode:
        code = []
        for i in range(4):
            while True:
                try:
                    num = int(input(f"Farbe {i + 1}: "))
                    if 1 <= num <= 8:
                        farbe = list(Farbe)[num - 1]  # Umwandlung Nummer -> Farbe
                        code.append(farbe)
                        break
                    else:
                        print("Zahl muss zwischen 1 und 8 sein!")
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
                schwarz_anz = int(input("Wie viele schwarze Pins(0-4): "))
                if 0 <= schwarz_anz <= 4:
                    break
            except ValueError:
                print("Bitte Zahl eingeben!")
        while  True:
            try:
                weiss_anz = int(input("Wie viele weisse Pins(0-4): "))
                if 0 <= weiss_anz <= 4:
                    if schwarz_anz + weiss_anz <= 4:
                        break
                    print(f"insgesamt stiftanzahl {schwarz_anz + weiss_anz} ist mehr als 4!")
            except ValueError:
                print("Bitte Zahl eingeben!")

        return RueckmeldungCode(schwarz_anz, weiss_anz)