from Farbcode import Farbcode
from Rater import Rater
from RueckmeldungCode import RueckmeldungCode
from Algorithmus import Algorithmus


class ComputerRater(Rater):
    versuche = []
    
    def __init__(self, algorithmus: Algorithmus, steck_plaetze=4, farbe_anzahl=6):
        self.algorithmus = algorithmus #jeder ComputerRater hat einen Algorithmus
        self.steck_plaetze = steck_plaetze
        self.farbe_anzahl = farbe_anzahl

    def code_herausfinden(self, rueckmeldung: RueckmeldungCode) -> Farbcode:
        if rueckmeldung:
            print(f"Rueckmeldung ist {rueckmeldung}!")
         
        geratener_farbcode = self.algorithmus.raten(rueckmeldung, self.steck_plaetze, self.farbe_anzahl) #der Farbcode der vom Algorithmus kommt
        print(f"vom PC geratener Farbcode: {geratener_farbcode}")

        print("Versuch gespeichert!")
        return geratener_farbcode


    
