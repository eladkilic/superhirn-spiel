from Farbe import Farbe


class Farbcode:

    def __init__(self, f1:Farbe, f2:Farbe, f3:Farbe, f4:Farbe) :
        self.f1 = f1
        self.f2 = f2
        self.f3 = f3
        self.f4 = f4
        self.code = [f1,f2,f3,f4]

    def __getitem__(self, index:int) -> Farbe:
        return self.code[index]

    def get_index(self, item:Farbe) -> int:
        return self.code.index(item)

    def __setitem__(self, index:int, value:Farbe):
        self.code[index] = value

    def __str__(self):
        farbcode =[]
        for c in self.code:
            if c is None:
                farbcode.append("GRAU")
            else:
                farbcode.append(c.name)

        return "[" + ", ".join(farbcode) + "]"






