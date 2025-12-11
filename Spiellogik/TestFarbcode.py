import pytest
from Farbcode import Farbcode
from Farbe import Farbe

def test_initialization() :
    code = Farbcode(Farbe.ROT, Farbe.GELB, Farbe.BLAU, Farbe.GRUEN)

    assert code.f1 == Farbe.ROT
    assert code.f2 == Farbe.GELB
    assert code.f3 == Farbe.BLAU
    assert code.f4 == Farbe.GRUEN


def test_get_item():
    code = Farbcode(Farbe.ROT, Farbe.GELB, Farbe.BLAU, Farbe.GRUEN)

    assert code.__getitem__(0) == Farbe.ROT
    assert code.__getitem__(1) == Farbe.GELB
    assert code.__getitem__(2) == Farbe.BLAU
    assert code.__getitem__(3) == Farbe.GRUEN

    assert code[0] == Farbe.ROT
    assert code[1] == Farbe.GELB
    assert code[2] == Farbe.BLAU
    assert code[3] == Farbe.GRUEN


def test_set_item():
    code = Farbcode(Farbe.ROT, Farbe.GELB, Farbe.BLAU, Farbe.GRUEN)
    code[1] = Farbe.BLAU

    assert code[1] == Farbe.BLAU
    assert code.code[1] == Farbe.BLAU
    #assert code.f2 == Farbe.BLAU


def test_get_index():
    code = Farbcode(Farbe.ROT, Farbe.GELB, Farbe.BLAU, Farbe.GRUEN)

    assert code.get_index(Farbe.ROT) == 0
    assert code.get_index(Farbe.GELB) == 1
    assert code.get_index(Farbe.BLAU) == 2
    assert code.get_index(Farbe.GRUEN) == 3


def test_get_index_not_found():
    code = Farbcode(Farbe.ROT, Farbe.ROT, Farbe.BLAU, Farbe.BLAU)

    with pytest.raises(ValueError):
        code.get_index(Farbe.GRUEN)


def test_str_representation():
    code = Farbcode(Farbe.ROT, Farbe.GELB, Farbe.BLAU, Farbe.GRUEN)

    expected = f"[{Farbe.ROT.name}, {Farbe.GELB.name}, {Farbe.BLAU.name}, {Farbe.GRUEN.name}]"
    assert str(code) == expected


def test_setitem_updates_instance_variables():
    code = Farbcode(Farbe.ROT, Farbe.GELB, Farbe.BLAU, Farbe.GRUEN)

    code[0] = Farbe.SCHWARZ # f1 schwarz
    code[1] = Farbe.WEISS # f2 weiss
    code[2] = Farbe.BRAUN # f3 braun
    code[3] = Farbe.ORANGE # f4 orange

    assert code.f1 == Farbe.ROT
    assert code.f2 == Farbe.GELB
    assert code.f3 == Farbe.BLAU
    assert code.f4 == Farbe.GRUEN

    assert code[0] == Farbe.SCHWARZ
    assert code[1] == Farbe.WEISS
    assert code[2] == Farbe.BRAUN
    assert code[3] == Farbe.ORANGE



