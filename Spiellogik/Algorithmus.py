from abc import ABC, abstractmethod
from collections import Counter
from Farbcode import Farbcode
from RueckmeldungCode import RueckmeldungCode
from Farbe import Farbe


class Algorithmus(ABC):

    def __init__(self):
        super().__init__()
        self.answer_list = []
        self.score_dictionary = {}
        self.alter_rateversuch = ()
        self.moegliche_geheimcodes = []


    @abstractmethod
    def raten(self, rueckmeldung: RueckmeldungCode, super_superhirn: bool):
        pass



class KnuthAlgorithmus(Algorithmus):

    def raten(self, rueckmeldung: RueckmeldungCode, super_superhirn: bool) -> Farbcode:
        #todo aus der Rückmeldung den guess farbcode holen

        

        if not self.answer_list:
            self.answer_list = self.erstelle_answer_list(super_superhirn) #Liste mit allen möglichen Farbkombinationen erstellen
        
        #wenn score dictionary noch nicht erstellt 
        if not self.score_dictionary:
            self.score_dictionary = self.erstelle_score_dictionary() #erstellen vom score dictionary
        
        #wenn erster Zug dann ist der erste Rateversuch 1, 1, 2, 2
        if not self.alter_rateversuch:
            neuer_ratecode = (1, 1, 2, 2)
            self.moegliche_geheimcodes = self.answer_list.copy()
            self.alter_rateversuch = neuer_ratecode
            #debug
            print("debug:erster Rateversuch")
        else:
            if not self.moegliche_geheimcodes:
                self.moegliche_geheimcodes = self.answer_list.copy() #wenn es noch keine Liste von möglichen Codes 
                                                                    #gibt wird erstmal die ganze answer_list benutzt
            
            neue_moegliche_geheimcodes = []
            for geheimcode, feedback in self.score_dictionary[self.alter_rateversuch].items():
                if feedback == rueckmeldung: #es werden nur geheimcodes in neue mögliche Geheimcodes aufgenommen die mit dem letzten Feedback übereinstimmen
                    neue_moegliche_geheimcodes.append(geheimcode)

            self.moegliche_geheimcodes = neue_moegliche_geheimcodes
            #debug
            print("mögliche Geheimcodes neu gesetzt")
            
            if len(self.moegliche_geheimcodes) == 1:
                neuer_ratecode = self.moegliche_geheimcodes[0]
            else:

                
                all_worst_cases = {}
                for testversuch in self.answer_list:
                    anz_feedbacks = {}
                    for geheimcode in self.moegliche_geheimcodes:
                        feedback = self.score_dictionary[testversuch][geheimcode]           
                        if feedback not in anz_feedbacks:
                            anz_feedbacks[feedback] = 1
                        else:
                            anz_feedbacks[feedback] += 1
                    if anz_feedbacks:
                        worst_case_anz = max(anz_feedbacks.values())
                    else:
                        worst_case_anz = 0


                    all_worst_cases[testversuch] = worst_case_anz

                niedrigster_worstcase = float('inf')
                for rateversuch, worst_case in all_worst_cases.items():
                    if worst_case < niedrigster_worstcase:
                        niedrigster_worstcase = worst_case
                        neuer_ratecode = rateversuch

        neuer_farbcode = [Farbe(f) for f in neuer_ratecode] #ratecode in Farbcode Objekt umwandeln
        return neuer_farbcode

    def cartesian_product(self, *farben, positions=4):
        #farben sind die die Farben die zur Verfügung stehen (6 für Superhirn, 8 für SuperSuperhirn)
        #positions ist die Anzahl der Positionen (4 für Superhirn, 5 für SuperSuperhirn)
        if positions < 0:
            raise ValueError("Positionen müssen größer als 0 sein")
        farben_als_tuple = tuple(farben) #wandelt die Liste mit dem Faben in tupel um

        result = [[]] #leere Liste erstellen
        for _ in range(positions):
            result = [x+[y] for x in result for y in farben_als_tuple]

        for product in result:
            yield tuple(product)
    

    #Liste mit allen möglichen Farbkombinationen erstellen
    def erstelle_answer_list(self, super_superhirn: bool): 

        if not super_superhirn: #wenn normaler Superhirn Spiel dann 6 Farben und 4 Positionen
            answer_list = self.cartesian_product(*[1, 2, 3, 4, 5, 6], positions=4)
        if super_superhirn:
            answer_list = self.cartesian_product(*[1, 2, 3, 4, 5, 6, 7, 8], positions=5)

            #debug
        print("answerList erstellt")
        return list(answer_list)
    

    def erstelle_score_dictionary(self):
        #score dictionary mit [Rateversuch][Geheimcode] -> Rückmeldung, also ein dict mit innerem dict
        for rateversuch in self.answer_list:
            inner_dict = {} #inneres dict erstellen
            for geheimcode in self.answer_list:
                anz_schwarz, anz_weiss = self.berechne_rueckmeldung(rateversuch, geheimcode) #für jeden geheimcode die rückmeldung berechnen
                inner_dict[geheimcode] = (anz_schwarz, anz_weiss) #Rückmeldung in innerem dict speichern
            self.score_dictionary[rateversuch] = inner_dict #inneres dict für jeden rateversuch speichern 

            #debug
        print("score_dict erstellt")
        return self.score_dictionary
         


    def berechne_rueckmeldung(self, rateversuch, geheimcode):
        anz_schwarz = 0
        rateversuch_list = list(rateversuch) #rateversuch Tupel in Liste umwandeln
        geheimcode_list = list(geheimcode)
        copy_rateversuchlist = rateversuch_list.copy()
        copy_geheimcodelist = geheimcode_list.copy()
        i = 0
        while i < len(copy_rateversuchlist):
            if copy_rateversuchlist[i] == copy_geheimcodelist[i]:
                anz_schwarz += 1
                copy_rateversuchlist.pop(i) #Element an index i aus Liste entfernen
                copy_geheimcodelist.pop(i)
            else:
                i += 1
            
        anz_weiss = 0
        #zählen wie oft jede Farbe im Rateversuch vorkommt
        for farbe in set(copy_rateversuchlist):
            anzahl_rateversuch = copy_rateversuchlist.count(farbe)
            anzahl_geheimcode = copy_geheimcodelist.count(farbe)
            anz_weiss += min(anzahl_rateversuch, anzahl_geheimcode)
    
        return anz_schwarz, anz_weiss
