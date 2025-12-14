from Farbcode import Farbcode
from Farbe import Farbe
from Codierer import Codierer
from Rater import Rater


class SuperHirnSpiel:
    def __init__(self, codierer:Codierer, rater:Rater, max_versuche:int, super_superhirn=False):
        self.codierer = codierer
        self.rater = rater
        self.max_versuche = max_versuche
        self.super_superhirn = super_superhirn

    def spielen(self):
        print("SUPERHIRN")

        # step 1: codierer legt geheimcode fest
        print("1=ROT, 2=GRÜN, 3=GELB, 4=BLAU, 5=ORANGE, 6=BRAUN, 7=WEIß, 8=SCHWARZ")
        print("\nstep 1- Codierer legt Geheimcode fest...")
        geheimcode = self.codierer.lege_geheim_code_fest()

        print(f"testing- geheimcode: {geheimcode}")

        letztes_feedback = None

        # step 2: rater ratet code
        print("\nstep 2- Rater versucht Code zu raten...")

        for versuch_nr in range(1, self.max_versuche):
            print(f"\n--- Versuch {versuch_nr}/{self.max_versuche} ---")

            print("Machen Sie ein Versuch! ")
            print("1=ROT, 2=GRÜN, 3=GELB, 4=BLAU, 5=ORANGE, 6=BRAUN, 7=WEIß, 8=SCHWARZ")
            # rateversuch eingeben
            versuch = self.rater.code_herausfinden(letztes_feedback)
            print(f"Dein Versuch: {versuch}")
            # bewertung holen
            feedback = self.codierer.bewerte_rater_versuch(versuch)
            print(f"Bewertung: {feedback}")

            letztes_feedback = feedback

            # prüfen ob gewonnen
            if feedback.schwarz_anz == 4:
                print("\nGEWONNEN!")
                print(f"Du hast die richtige Code in {versuch_nr} Versuchen erraten!")
                print(f"Geheimcode war: {geheimcode}")
                return True

        print("\nVERLOREN!")
        print(f"Die Geheimcode war: {geheimcode}")
        return False


    def get_super_superhirn(self): #Funktion die zurückgibt ob es SuperSuperhirn ist
        return self.super_superhirn