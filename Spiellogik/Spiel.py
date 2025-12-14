from abc import ABC,abstractmethod
import numpy as np
import keyboard

from Zug import Zug


class Spiel(ABC):

    def __init__(self,steck_plaetz,farbe_anzahl,codierer,rater,anleitung,sprache):
        """

        :param steck_plaetz: Anzahl der Steckplätze für den Farbcode.
        :param farbe_anzahl: Anzahl der Farben für den Farbcode
        :param codierer: Spielrolle, die die Rückmeldung zum gegebenen Farbcode liefert.
        :param rater: Spielrolle, die eine Schätzung für den zu erratenden Farbcode abgibt.
        :param anleitung: Anleitung zum Spiel.
        :param sprache: Sprache des Spiels.
        """
        self._steck_plaetz = steck_plaetz
        self._farbe_anzahl = farbe_anzahl
        self._codierer = codierer
        self._rater = rater
        self._max_versuch = 10 # Maximale Anzahl an Versuchen
        self._zug_list = [] # Liste von Zügen
        self._anleitung = anleitung
        self._sprache = sprache


    @property
    def steck_plaetz(self):
        return self._steck_plaetz

    @property
    def farbe_anzahl(self):
        return self._farbe_anzahl

    @property
    def codierer(self):
        return self._codierer

    @property
    def rater(self):
        return self._rater

    @property
    def anleitung(self):
        return self._anleitung

    @property
    def sprache(self):
        return self._sprache


    def speichern(self):
        """Jeder Versuch wird in der Liste `zug` gespeichert.

        :param farbcode: Der vom Rater erzeugte Schätzungscode (Frage).
        :param ruckmeldung_code: Die vom Codierer gelieferte Bewertung (Antwort) zum geschätzten Code.
        """
        # kein parameter für rater code_herausfinden, falls es der erste Zug ist
        if self._zug_list is None:
            letzte_rueckmeldung = None
        else:
            letzte_rueckmeldung = self._zug_list[-1]

        farbcode = self._rater.code_herausfinden(letzte_rueckmeldung)
        ruckmeldung_code = self._codierer.lege_geheim_code_fest(farbcode)
        neue_zug = Zug(farbcode, ruckmeldung_code)
        self._zug_list.append(neue_zug)


    @property
    def _alle_zuege(self):
        return self._zug_list



    def berechnung_rueckmeldung(self, geschaetzte_code, verdeckte_code):
        """
        Die Anzahl von Rückmeldung (Wie viele schwarze Stifte und
        wie viele weissen Stifte davon) wird berechnet.
        :param geschaetzte_code: Schätzung von Rater
        :param verdeckte_code: Schätzung von Codierer
        :return: Tupel Anzahl von Schwarze und Weisse stifte
        """
        # Variable zur Zählung richtige Farbe in richtige Position
        schwarzen_stift = 0

        # Varilable zur Zählung richtige Farbe in falsche Position
        weissen_stift = 0

        geschaetze_farbcode_list = geschaetzte_code.copy()
        verdeckte_code_list = verdeckte_code.copy()

        # Überprüfung, wie viele davon schwarze Stift(e)
        for i in range(len(geschaetzte_code)):
            if geschaetzte_code[i] == verdeckte_code[i]:
                schwarzen_stift += 1

                geschaetze_farbcode_list[i] = -1
                verdeckte_code_list[i] = -1

        #Überprüfung, wie viele davon weiße Stift(e)
        for i in range(len(geschaetzte_code)):
            if geschaetzte_code[i] != -1 and geschaetzte_code[i] in verdeckte_code_list:
                weissen_stift +=1

            # Die Elemente mit -1 einsetzen, um Doppelnutzung zu vermeiden
            verdeckte_code_list[verdeckte_code_list.index(geschaetzte_code[i])] = -1
            geschaetzte_code[i] = -1

        return schwarzen_stift, weissen_stift




class SuperHirn(Spiel):

    @property
    def steck_plaetz(self):
        """
        In dem Modus Superhirn gibt es
        insgesamt vier gesteckte Plätz
        :return: 4
        """
        return 4

    @property
    def farbe_anzahl(self):
        """
        In dem Modus Superhirn steht es
        sechs Farben zur Verfügung
        :return: 6
        """
        return 6



class SuperSuperHirn(Spiel):

    @property
    def steck_plaetz(self):
        """
        In dem Modus Superhirn gibt es
        insgesamt fünf gesteckte Plätz
        :return: 5
        """
        return 5

    @property
    def farbe_anzahl(self):
        """
        In dem Modus Superhirn steht es
        acht Farben zur Verfügung
        :return: 8
        """
        return 8


