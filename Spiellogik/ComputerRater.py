from Farbcode import Farbcode
from Rater import Rater
from RueckmeldungCode import RueckmeldungCode
from Algorithmus import Algorithmus


class ComputerRater(Rater):

    versuche = []
    
    def __init__(self, algorithmus: Algorithmus, super_superhirn=False):
        self.algorithmus = algorithmus #jeder ComputerRater hat einen Algorithmus
        self.super_superhirn = super_superhirn

    def code_herausfinden(self, rueckmeldung: RueckmeldungCode) -> Farbcode:
        if rueckmeldung:
            print(f"Rueckmeldung ist {rueckmeldung}!")
         
        geratener_farbcode = self.algorithmus.raten(rueckmeldung, self.super_superhirn) #der Farbcode der vom Algorithmus kommt
        print(f"vom PC geratener Farbcode: {geratener_farbcode}")

        print("Versuch gespeichert!")
        return geratener_farbcode


    
