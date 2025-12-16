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
        self.schon_geratene_codes = []


    @abstractmethod
    def raten(self, rueckmeldung: RueckmeldungCode, steck_plaetze, farbe_anzahl):
        pass



class KnuthAlgorithmus(Algorithmus):

    def raten(self, rueckmeldung: RueckmeldungCode, steck_plaetze, farbe_anzahl) -> Farbcode:
        if steck_plaetze == 4 and farbe_anzahl == 6:
            super_superhirn = False
        if steck_plaetze == 5 and farbe_anzahl == 8:
            super_superhirn = True
        
        #todo aus der Rückmeldung den guess farbcode holen
        print("\n=== DEBUG NEUER RATE-VORGANG ===")

        #debug
        print(f"\n[1] BEREITS GERATENE CODES ({len(self.schon_geratene_codes)}):")
        for code in list(self.schon_geratene_codes)[-10:]:  # Letzte 10
            print(f"  - {code}")

        print(f"DEBUG: answer_list Länge: {len(self.answer_list) if self.answer_list else 'leer'}")

        #erster zug
        if not self.answer_list and rueckmeldung == None: 
            self.answer_list = self.erstelle_answer_list(super_superhirn) #Liste mit allen möglichen Farbkombinationen erstellen
            print(f"DEBUG: answer_list neu erstellt, Länge: {len(self.answer_list)}")
        
        print(f"DEBUG: score_dictionary existiert: {bool(self.score_dictionary)}")

        #wenn score dictionary noch nicht erstellt 
        if not self.score_dictionary:
            self.score_dictionary = self.erstelle_score_dictionary() #erstellen vom score dictionary
            print("DEBUG: score_dictionary neu erstellt")
            #auch debug:
            if self.score_dictionary:
                first_key = list(self.score_dictionary.keys())[0]
                first_value = list(self.score_dictionary[first_key].values())[0]
                print(f"   - Erster Key: {first_key}")
                print(f"   - Beispiel Feedback: {first_value}")
                print(f"   - Keys im score_dict (erste 5): {list(self.score_dictionary.keys())[:5]}")
        

        #wenn erster Zug dann ist der erste Rateversuch 1, 1, 2, 2
        if not self.alter_rateversuch:
            neuer_ratecode = (1, 1, 2, 2)
            print("DEBUG: ERSTER ZUG: rate (1,1,2,2)")
            self.moegliche_geheimcodes = self.answer_list.copy()
            self.alter_rateversuch = neuer_ratecode
            #debug
            print("debug:erster Rateversuch")
        else:
            print("   → FOLGEZUG")
            print(f"   - rueckmeldung Parameter: {rueckmeldung}")
            
            #Anzahl der schwarzen und weissen pins aus dem Rückmeldung code holen
            schwarz_anz = 0
            weiss_anz = 0
            for pin in rueckmeldung:
                if pin == Farbe.SCHWARZ:
                    schwarz_anz += 1
                if pin == Farbe.WEISS:
                    weiss_anz += 1

            rueckmeldung_tupel = (schwarz_anz, weiss_anz) #Tupel mit der Rückmeldung erstellen
            print(f"DEBUG: Extrahiertes Tupel: ({schwarz_anz}, {weiss_anz})")
            print(f"DEBUG: Pins gezählt: {schwarz_anz} schwarz, {weiss_anz} weiss")
            if not self.moegliche_geheimcodes:
                self.moegliche_geheimcodes = self.answer_list.copy() #wenn es noch keine Liste von möglichen Codes 
                                                                    #gibt wird erstmal die ganze answer_list benutzt
            
            
            neue_moegliche_geheimcodes = []
            for geheimcode, feedback in self.score_dictionary[self.alter_rateversuch].items():
                if feedback == rueckmeldung_tupel: #es werden nur geheimcodes in neue mögliche Geheimcodes aufgenommen die mit dem letzten Feedback übereinstimmen
                    if geheimcode not in self.schon_geratene_codes: #nur geheimcode reintun die nicht schonmal geraten wurden
                        neue_moegliche_geheimcodes.append(geheimcode)

            self.moegliche_geheimcodes = neue_moegliche_geheimcodes
            #debug
            print("mögliche Geheimcodes neu gesetzt")
            print(f"DEBUG: moegliche_geheimcodes Länge: {len(self.moegliche_geheimcodes)}")
            
            print(f"DEBUG: moegliche_geheimcodes Länge: {len(self.moegliche_geheimcodes)}")
            if len(self.moegliche_geheimcodes) == 0:
                print("⚠️  WARNUNG: Keine möglichen Codes mehr!")
                print(f"  Rückmeldung war: {rueckmeldung_tupel}")
                print(f"  Letzter Rateversuch: {self.alter_rateversuch}")#debug ende
            
            if len(self.moegliche_geheimcodes) == 1:
                neuer_ratecode = self.moegliche_geheimcodes[0]
            else:
                ungeratene_codes = [code for code in self.answer_list if code not in self.schon_geratene_codes]
                all_worst_cases = {}
                for testversuch in ungeratene_codes:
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

                    #debug
                print("DEBUG: Min-Max Auswahl:")
                print(f"  - Mögliche Codes: {len(self.moegliche_geheimcodes)}")
                print(f"  - Getestete Codes: {len(all_worst_cases)}")
                    
                sorted_cases = sorted(all_worst_cases.items(), key=lambda x: x[1])[:5]
                print("  - Top 5 Kandidaten:")
                for code, worst_case in sorted_cases:
                    print(f"    {code}: worst-case = {worst_case}")#debug ende

                niedrigster_worstcase = float('inf')
                for rateversuch, worst_case in all_worst_cases.items():
                    if worst_case < niedrigster_worstcase:
                        niedrigster_worstcase = worst_case
                        neuer_ratecode = rateversuch

        #debug
        self.test_meine_rueckmeldung()
        
        self.schon_geratene_codes.append(neuer_ratecode)
        neuer_farbcode = [Farbe(f) for f in neuer_ratecode] #ratecode in Farbcode Objekt umwandeln
        return Farbcode(neuer_farbcode)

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


    def test_meine_rueckmeldung(self):
        """Testet deine berechne_rueckmeldung Funktion"""
        print("\n" + "="*60)
        print("TEST meiner berechne_rueckmeldung()")
        print("="*60)
    
        test_faelle = [
            ((1, 1, 2, 2), (1, 1, 1, 1), (2, 0), "Dein Fall 1"),
            ((1, 2, 3, 4), (1, 1, 1, 1), (1, 0), "Dein Fall 2"),
            ((1, 1, 1, 1), (1, 1, 1, 1), (4, 0), "Volltreffer"),
            ((1, 2, 1, 2), (2, 1, 2, 1), (0, 4), "Alle vertauscht"),
            ((1, 1, 2, 2), (1, 2, 1, 2), (2, 2), "2+2"),
        ]
    
        alle_richtig = True
    
        for rate, geheim, erwartet, beschreibung in test_faelle:
            result = self.berechne_rueckmeldung(rate, geheim)
            ist_richtig = result == erwartet
            alle_richtig = alle_richtig and ist_richtig
        
            symbol = "✓" if ist_richtig else "❌"
            print(f"\n{symbol} {beschreibung}")
            print(f"  Rate:    {rate}")
            print(f"  Geheim:  {geheim}")
            print(f"  Erwartet: {erwartet}")
            print(f"  Bekommen: {result}")
        
            if not ist_richtig:
                print("  ⚠️  FEHLER!")
    
        print("\n" + "="*60)
        if alle_richtig:
            print("✅ ALLE TESTS BESTANDEN!")
        else:
            print("❌ FEHLER GEFUNDEN!")
        print("="*60)