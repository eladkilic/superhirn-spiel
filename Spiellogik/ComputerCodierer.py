import random
import time
from Codierer import Codierer
from Farbcode import Farbcode
from Farbe import Farbe
from RueckmeldungCode import RueckmeldungCode

class ComputerCodierer(Codierer):
    def __init__(self, algorithmus=None, steck_plaetze=5, farbe_anzahl=6):
        super().__init__()
        self.algorithmus = algorithmus
        self.steck_plaetze = steck_plaetze
        self.farbe_anzahl = farbe_anzahl
        self.geheim_code = None

    def lege_geheim_code_fest(self) -> Farbcode:
        """wählt random ein geheim code"""
        farben = list(Farbe)[:self.farbe_anzahl]
        code_farben = random.choices(farben, k=self.steck_plaetze)
        self.geheim_code = Farbcode(*code_farben)
        return self.geheim_code

    def bewerte_rater_versuch(self, gegebene_farbcode: Farbcode) -> RueckmeldungCode:
        if len(gegebene_farbcode.code) != self.steck_plaetze:
            raise ValueError(f"Rateversuch muss {self.steck_plaetze} Farben haben, hat aber {len(gegebene_farbcode.code)}")

        geheim = list(self.geheim_code.code)
        guess = list(gegebene_farbcode.code)

        schwarz_anz = 0
        weiss_anz = 0

        for i in range(self.steck_plaetze):
            if guess[i] == geheim[i]:
                schwarz_anz += 1
                guess[i] = None #bewertet
                geheim[i] = None #bewertet

        for i in range(self.steck_plaetze):
            if guess[i] is not None: #noch nicht bewertet
                if guess[i] in geheim:
                    weiss_anz += 1
                    index = geheim.index(guess[i])
                    geheim[index] = None

        bewertung = RueckmeldungCode(schwarz_anz, weiss_anz, self.steck_plaetze)
        return bewertung

    def versuch_delay(self, sekunden:float):
        time.sleep(sekunden)

    def algorithmus_waehlen(self) -> bool:
        return self.algorithmus is not None



