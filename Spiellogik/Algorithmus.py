from abc import ABC, abstractmethod
from Farbe import Farbe
from Farbcode import Farbcode
from RueckmeldungCode import RueckmeldungCode

class Algorithmus(ABC):

    def __init__(self):
        super().__init__()


    @abstractmethod
    def raten(self, rueckmeldung: RueckmeldungCode):
        pass



class KonkreterAlgorithmus1(Algorithmus):

    def raten(self, rueckmeldung: RueckmeldungCode) -> Farbcode:
        #todo aus der Rückmeldung den guess farbcode holen

        farben = []
        farben.append(Farbe.BLAU)
        farben.append(Farbe.BLAU)
        farben.append(Farbe.BLAU)
        farben.append(Farbe.BLAU)

        return Farbcode(*farben) #farben aus der Liste in Farbcode entpacken
        

