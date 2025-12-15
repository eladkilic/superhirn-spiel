import unittest

from spiellogic.Codierer import Codierer
from spiellogic.MenschCodierer import MenschCodierer
from spiellogic.MenschRater import MenschRater
from spiellogic.Rater import Rater
from spiellogic.Spiel import Spiel, SuperHirn, Anleitung, Sprache, Deutsch
from spiellogic.Farbe import Farbe
from spiellogic.Farbcode import Farbcode


# Mock Feedback, der die Anzahl von schwarze und weisse Stifte zurückgibt
class MockFeedback:

    def __init__(self, schwarz_anz, weisse_anz):
        self.schwarz_anz = schwarz_anz
        self.weisse_anz = weisse_anz

# Unittest-Klasse mit Testfällen
class TestMethods(unittest.TestCase):

    #Gewinnen im ersten Versuch
    def test_gewinn_im_ersten_versuch(self):
        class MockCodierer:
            def lege_geheim_code_fest(self):
                return ["ROT", "ROT", "ROT", "ROT"]

            def bewerte_rater_versuch(self, versuch):
                return MockFeedback(schwarz_anz=4, weisse_anz=0)

        class MockRater:
            def code_herausfinden(self, letztes_feedback):
                return ["ROT", "ROT", "ROT", "ROT"]

        codierer = MockCodierer()
        rater = MockRater()
        spiel = SuperHirn(SuperHirn.steck_plaetz, SuperHirn.farbe_anzahl, codierer, rater, Anleitung(Anleitung.handbuch), Deutsch())

        result = spiel.spielen()

        # Erwartung spielen returns true
        # und Zugliste enthält 1 Zug
        self.assertTrue(result)
        self.assertEqual(len(spiel.alle_zuege), 1)

    # Der Geheimcode wurde nach mehrerer Versuche richtig eingschätzt
    # nach zweite Versuch wird gewonnen
    def test_gewinn_nach_mehreren_versuch(self):
        class MockCodierer:

            def __init__(self):
                self.calls = 0

            def lege_geheim_code_fest(self):
                return ["ROT", "ROT", "ROT", "ROT"]

            def bewerte_rater_versuch(self, versuch):
                self.calls += 1
                #erste versuch gewonnen
                if self.calls == 1:
                    return MockFeedback(schwarz_anz=3, weisse_anz=0)
                #zweite versuch gewonnen
                return MockFeedback(schwarz_anz=4, weisse_anz=0)

        class MockRater:

            def __init__(self):
                self.calls = 0

            def code_herausfinden(self, letztes_feedback):
                self.calls += 1

                if self.calls == 1:
                    return ["ROT", "ROT", "BLAU", "ROT"]
                return ["ROT", "ROT", "ROT", "ROT"]

        codierer = MockCodierer()
        rater = MockRater()
        spiel = SuperHirn(SuperHirn.steck_plaetz, SuperHirn.farbe_anzahl, codierer, rater,
                          Anleitung(Anleitung.handbuch), Deutsch())

        result = spiel.spielen()

        #true, weil nach 2. Versucht wurde die geheimcode richtig geschätzt
        # es gibt insgesamt 2 Züge Objekte in zug liste
        self.assertTrue(result)
        self.assertEqual(len(spiel.alle_zuege), 2)

    # Verloren nach mehrere versuchen
    # Für Codierer und Rater Mock Klassen werden erstellt.
    # die schwarze und weisse stiften sind immer als 0 eingesetzt
    def test_verloren_nach_mehreren_versuch(self):

        class MockCodierer:

            def lege_geheim_code_fest(self):
                return ["ROT", "ROT", "ROT", "ROT"]

            def bewerte_rater_versuch(self, versuch):
                return MockFeedback(schwarz_anz=0,weisse_anz=0)

        #verloren nach mehreren Versuchen
        class MockRater:
            def code_herausfinden(self, letztes_feedback):
                return ["ROT", "ROT", "BLAU", "ROT"]

        codierer = MockCodierer()
        rater = MockRater()

        spiel = Spiel(4,6,codierer,rater, Anleitung(Anleitung.handbuch),Deutsch())

        result = spiel.spielen()
        # False, weil auch nach mehreren Versuchen keine richtige Schätzung erfolgt.
        self.assertFalse(result)

if __name__ == '__main__':
    unittest.main()