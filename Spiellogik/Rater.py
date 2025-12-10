from abc import ABC, abstractmethod

from RueckmeldungCode import RueckmeldungCode
from Farbcode import Farbcode


class Rater(ABC):
    @abstractmethod
    def code_herausfinden(self, rueckmeldung: RueckmeldungCode) -> Farbcode:
        pass


    def bekommt_vier_stellige_farbcode(self):
        pass