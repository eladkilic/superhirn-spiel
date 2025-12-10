from abc import ABC, abstractmethod
from RueckmeldungCode import RueckmeldungCode
from Farbcode import Farbcode


class Codierer(ABC):

    def __init__(self):
        self.geheim_code: Farbcode = Farbcode(None, None, None, None)
        self.bewertung: RueckmeldungCode = RueckmeldungCode(0,0)

    @abstractmethod
    def lege_geheim_code_fest(self) -> Farbcode:
        pass

    @abstractmethod
    def bewerte_rater_versuch(self, gegebene_farbcode:Farbcode) -> RueckmeldungCode:
        pass

    @property
    def farbcode(self):
        return self.geheim_code

    def empfaenge_raterversuch(self):
        """später für netzwerk"""
        pass

    def algorithmus_waehlen(self) -> bool:
        """zeigt ob algorithmus verwendet wird"""
        return False #standard->kein algo








