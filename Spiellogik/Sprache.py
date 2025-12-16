from translate import Translator
from abc import ABC, abstractmethod

class Sprache(ABC):

    @abstractmethod
    def get_sprache(self):
        pass

class Deutsch(Sprache):

    def get_sprache(self):
        # hier Funktion für die Sprache implementieren
        in_deutsch = Translator(to_lang="de")
        uebersetzung = in_deutsch.translate("Welcome.")
        print(uebersetzung)

beispiel = Deutsch()
beispiel.get_sprache()

class Englisch(Sprache):

    def get_sprache(self):
        # hier Funktion für die Sprache implementieren
        in_englisch = Translator(to_lang="en")
        uebersetzung = in_englisch.translate("Wilkommen.")
        print(uebersetzung)
