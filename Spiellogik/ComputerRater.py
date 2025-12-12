from Farbcode import Farbcode
from Rater import Rater
from RueckmeldungCode import RueckmeldungCode
import Algorithmus


class ComputerRater(Rater):

    versuche = []
    
    def __init__(self, algorithmus: Algorithmus):
        self.algorithmus = algorithmus #jeder ComputerRater hat einen Algorithmus

    def code_herausfinden(self, rueckmeldung: RueckmeldungCode) -> Farbcode:
        if rueckmeldung:
            print(f"Rueckmeldung ist {rueckmeldung}!")
         
        geratener_farbcode = self.algorithmus.raten(rueckmeldung) #der Farbcode der vom Algorithmus kommt
        print(f"vom PC geratener Farbcode: {geratener_farbcode}")

        print("Versuch gespeichert!")
        return geratener_farbcode


    
