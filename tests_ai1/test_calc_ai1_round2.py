
import pytest
import calc


# ==========================================
# LETTER_GRADE
# ==========================================

@pytest.mark.parametrize(
    "score, expected",
    [
        (-0.001, None),
        (0, "F"),
        (59.99, "F"),
        (59.999, "F"),
        (60, "D"),
        (60.001, "D"),
        (69.99, "D"),
        (70, "C"),
        (70.001, "C"),
        (79.99, "C"),
        (80, "B"),
        (80.001, "B"),
        (89.99, "B"),
        (90, "A"),
        (90.001, "A"),
        (100, "A"),
        (100.001, None),
    ],
)
def test_letter_grade_boundaries(score, expected):
    if expected is None:
        with pytest.raises(ValueError):
            calc.letter_grade(score)
    else:
        assert calc.letter_grade(score) == expected


# ==========================================
# GPA
# ==========================================

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([100], 4.0),
        ([90], 4.0),
        ([80], 3.0),
        ([70], 2.0),
        ([60], 1.0),
        ([0], 0.0),
        ([90, 90], 4.0),
        ([90, 80], 3.5),
        ([80, 70], 2.5),
        ([70, 60], 1.5),
        ([60, 0], 0.5),
        ([90, 80, 70, 60, 0], 2.0),
        ([100, 100, 100], 4.0),
        ([0, 0, 0], 0.0),
    ],
)
def test_gpa_valid(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize(
    "scores",
    [
        [],
        None,
    ],
)
def test_gpa_empty(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


@pytest.mark.parametrize(
    "scores",
    [
        [-1],
        [101],
        [-0.01],
        [100.01],
        [90, -1],
        [90, 101],
    ],
)
def test_gpa_invalid(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


# ==========================================
# SCHOLARSHIP
# ==========================================

@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected",
    [
        # 100-ийн босго
        (3.8, 15, False, 100),
        (4.0, 15, False, 100),
        (3.8, 16, False, 100),
        (3.79, 15, False, 70),
        (3.8, 14, False, 70),

        # 70-ийн босго
        (3.4, 12, False, 70),
        (3.5, 12, False, 70),
        (3.4, 13, False, 70),
        (3.39, 12, False, 50),
        (3.4, 11, False, 50),

        # 50-ийн босго
        (3.0, 0, False, 50),
        (3.0, 1, False, 50),
        (3.2, 10, False, 50),
        (2.99, 15, False, 0),

        # Доод болон дээд хязгаар
        (0, 0, False, 0),
        (4, 0, False, 50),
        (4, 15, False, 100),

        # Зөрчилтэй үед үргэлж 0
        (4.0, 15, True, 0),
        (3.8, 15, True, 0),
        (3.4, 12, True, 0),
        (3.0, 0, True, 0),
        (0, 0, True, 0),
    ],
)
def test_scholarship_rules(
    gpa_val, credits, violation, expected
):
    assert calc.scholarship(
        gpa_val, credits, violation
    ) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-0.001, 15),
        (-1, 0),
        (4.001, 15),
        (5, 20),
        (3.5, -0.001),
        (3.5, -1),
    ],
)
def test_scholarship_invalid(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


# ==========================================
# TOTAL_SCORE
# ==========================================

@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 10, 0, 20),
        (0, 0, 0, 0, 30, 30),
        (5, 20, 5, 5, 15, 50),
        (10, 40, 0, 0, 30, 80),
        (0, 0, 10, 10, 30, 50),
    ],
)
def test_total_score_valid(
    att, lab, quiz1, quiz2, exam, expected
):
    result = calc.total_score(
        att, lab, quiz1, quiz2, exam
    )

    assert result == expected
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (-0.001, 20, 5, 5, 15),
        (10.001, 20, 5, 5, 15),
        (-1, 20, 5, 5, 15),
        (11, 20, 5, 5, 15),

        (5, -0.001, 5, 5, 15),
        pytest.param(
            5, 40.001, 5, 5, 15,
            marks=pytest.mark.xfail(
                reason="calc.py bug: lab upper limit is 50, spec says 40",
                strict=True,
            ),
        ),
        (5, -1, 5, 5, 15),
        pytest.param(
            5, 41, 5, 5, 15,
            marks=pytest.mark.xfail(
                reason="calc.py bug: lab upper limit is 50, spec says 40",
                strict=True,
            ),
        ),

        (5, 20, -0.001, 5, 15),
        (5, 20, 10.001, 5, 15),
        (5, 20, 5, -0.001, 15),
        (5, 20, 5, 10.001, 15),

        (5, 20, 5, 5, -0.001),
        (5, 20, 5, 5, 30.001),
        (5, 20, 5, 5, -1),
        (5, 20, 5, 5, 31),
    ],
)
def test_total_score_invalid(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


# ==========================================
# TOTAL_SCORE SPECIFICATION REGRESSION
# ==========================================

def test_lab_score_40_is_valid():
    assert calc.total_score(0, 40, 0, 0, 0) == 40

@pytest.mark.xfail(reason="calc.py bug: lab upper limit is 50, spec says 40", strict=True)
def test_lab_score_above_40_is_invalid():
    with pytest.raises(ValueError):
        calc.total_score(0, 41, 0, 0, 0)


def test_total_score_maximum_is_100():
    result = calc.total_score(10, 40, 10, 10, 30)
    assert result == 100


def test_total_score_minimum_is_zero():
    result = calc.total_score(0, 0, 0, 0, 0)
    assert result == 0
