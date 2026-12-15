#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_36 = calc_.gpa(scores=b"R\x05")
    assert var_36 == pytest.approx(1.5, abs=0.01, rel=0.01)


def test_1():
    var_36 = calc_.gpa(scores=b"R\x05")
    assert var_36 == pytest.approx(1.5, abs=0.01, rel=0.01)
    var_37 = calc_.scholarship(gpa_val=var_36, credits=var_36, has_violation=var_36)
    assert var_37 == 0


def test_2():
    var_0 = False
    var_46 = calc_.total_score(
        att=True, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_46 == 1


def test_3():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"'\x0b\x7f9I\xa0\x14\xa1\xc0\xf9.\xbe;G\xb4\xc5\x01")


def test_4():
    var_0 = lambda *args, **kwargs: -2356
    with pytest.raises(ValueError):
        calc_.total_score(
            att=1409,
            lab=var_0,
            quiz1=complex(127.7, -877.0830908),
            quiz2=(False, 1253.19),
            exam=var_0,
        )


def test_5():
    var_0 = complex
    var_1 = calc_.scholarship(gpa_val=True, credits=70, has_violation=var_0)
    assert var_1 == 0
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_1, credits=-3013.95, has_violation=var_0)


def test_6():
    var_47 = -936
    var_54 = calc_.gpa(scores=b"R\x05")
    assert var_54 == pytest.approx(1.5, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.letter_grade(score=var_47)


def test_7():
    var_36 = calc_.gpa(scores=b"OQ")
    assert var_36 == pytest.approx(2.5, abs=0.01, rel=0.01)
    var_37 = calc_.scholarship(gpa_val=var_36, credits=var_36, has_violation=set())
    assert var_37 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_37)


def test_8():
    var_64 = calc_.gpa(scores=[True, False])
    assert var_64 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_65 = calc_.scholarship(gpa_val=var_64, credits=var_64, has_violation=var_64)
    assert var_65 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_64, lab=-1258.11, quiz1=(), quiz2=var_65, exam=var_64)


def test_9():
    var_64 = calc_.gpa(scores=b"R\x05")
    assert var_64 == pytest.approx(1.5, abs=0.01, rel=0.01)
    var_65 = calc_.scholarship(gpa_val=var_64, credits=var_64, has_violation=var_64)
    assert var_65 == 0
    var_67 = int
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=641, credits={}, has_violation=var_67)


def test_10():
    var_0 = -983
    var_114 = complex
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_0, credits=True, has_violation=var_114)


def test_11():
    var_0 = True
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0,
            lab=var_0,
            quiz1=866,
            quiz2=var_0,
            exam=complex(3244.7772, -1695.549),
        )


def test_12():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-693, lab=tuple, quiz1=None, quiz2=710, exam=calc_.scholarship
        )


def test_13():
    var_64 = calc_.gpa(scores=(False,))
    assert var_64 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_65 = calc_.scholarship(gpa_val=var_64, credits=var_64, has_violation=var_64)
    assert var_65 == 0


def test_14():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"[G\xd0\xe7\x02\xe9jaR[L\x00}@6M\xdb\xe1!")


def test_15():
    var_64 = calc_.gpa(scores=b"F'M8")
    assert var_64 == pytest.approx(1.0, abs=0.01, rel=0.01)


def test_16():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"?r")


def test_17():
    var_0 = False
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=-78.75, quiz2=var_0, exam=var_0)


def test_18():
    var_0 = False
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=1569.44, exam=3222)


def test_19():
    var_0 = False
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=82, quiz1=var_0, quiz2=(-3573,), exam=var_0)


def test_20():
    var_0 = True
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=-1403)


def test_21():
    var_36 = calc_.gpa(scores=b"R\x05")
    assert var_36 == pytest.approx(1.5, abs=0.01, rel=0.01)
    var_37 = calc_.scholarship(gpa_val=var_36, credits=var_36, has_violation=set())
    assert var_37 == 0
    var_49 = calc_.total_score(
        att=var_37, lab=var_37, quiz1=var_36, quiz2=var_37, exam=0
    )
    assert var_49 == pytest.approx(1.5, abs=0.01, rel=0.01)
    var_52 = calc_.scholarship
    with pytest.raises(ValueError):
        calc_.total_score(att=var_36, lab=var_36, quiz1=3.4, quiz2=-2248, exam=var_52)


def test_22():
    var_0 = 9
    var_121 = calc_.total_score(
        att=True, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_121 == 37
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_121, quiz1=var_0, quiz2=True, exam=var_121)


def test_23():
    var_36 = calc_.gpa(scores=b"R")
    assert var_36 == pytest.approx(3.0, abs=0.01, rel=0.01)
    var_37 = calc_.scholarship(gpa_val=var_36, credits=var_36, has_violation=set())
    assert var_37 == 50
