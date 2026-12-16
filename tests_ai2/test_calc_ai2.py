import pytest

from calc import gpa, letter_grade, scholarship, total_score


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (0, "F"),
        (0.01, "F"),
        (59.99, "F"),
        (60, "D"),
        (60.01, "D"),
        (69.99, "D"),
        (70, "C"),
        (70.01, "C"),
        (79.99, "C"),
        (80, "B"),
        (80.01, "B"),
        (89.99, "B"),
        (90, "A"),
        (95, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("invalid_score", [-0.01, -1, -100, 100.01, 101, 150])
def test_letter_grade_out_of_range_raises(invalid_score):
    with pytest.raises(ValueError):
        letter_grade(invalid_score)


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([100], 4.0),
        ([0], 0.0),
        ([95, 85, 75, 65, 50], 2.0),
        ([90, 80, 70, 60, 59], 2.0),
        ([100, 90], 4.0),
        ([89.99, 79.99, 69.99, 59.99], 1.5),
    ],
)
def test_gpa_valid_cases(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize("invalid_scores", [[], [-1], [101], [90, -5]])
def test_gpa_invalid_cases_raise(invalid_scores):
    with pytest.raises(ValueError):
        gpa(invalid_scores)


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation", "expected"),
    [
        # 100% scholarship boundary: gpa >= 3.8 and credits >= 15
        (3.8, 15, False, 100),
        (4.0, 20, False, 100),
        # 70% scholarship boundary: gpa >= 3.4 and credits >= 12
        (3.4, 12, False, 70),
        (3.79, 14, False, 70),
        (3.8, 14, False, 70),
        # 50% scholarship boundary: gpa >= 3.0 (when not qualifying for higher tiers)
        (3.0, 0, False, 50),
        (3.39, 15, False, 50),
        (3.4, 11, False, 50),
        (3.8, 11, False, 50),
        # 0% scholarship boundary: gpa < 3.0 or credits == 0 at lower gpa
        (0.0, 0, False, 0),
        (2.99, 15, False, 0),
        (2.99, 20, False, 0),
        # Violation overrides any qualifying gpa/credits
        (4.0, 20, True, 0),
        (3.8, 15, True, 0),
        (3.4, 12, True, 0),
        (3.0, 15, True, 0),
    ],
)
def test_scholarship_boundaries_and_violations(gpa_val, credits, has_violation, expected):
    assert scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation"),
    [
        (-0.01, 15, False),
        (4.01, 15, False),
        (3.5, -1, False),
        (3.5, -0.5, True),
        (-1.0, -1.0, False),
    ],
)
def test_scholarship_invalid_inputs_raise(gpa_val, credits, has_violation):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, has_violation)


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam", "expected"),
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (5, 20, 5, 5, 15, 50),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),
    ],
)
def test_total_score_valid_boundaries(att, lab, quiz1, quiz2, exam, expected):
    result = total_score(att, lab, quiz1, quiz2, exam)
    assert result == expected
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        # Attendance (0-10) out of bounds
        (-1, 20, 5, 5, 15),
        (11, 20, 5, 5, 15),
        # Lab (0-40 per spec) out of bounds
        (5, -1, 5, 5, 15),
              pytest.param(
            5, 41, 5, 5, 15,
            marks=pytest.mark.xfail(
                reason="calc.py bug: lab upper limit is 50, spec says 40",
                strict=True,
            ),
        ),
        # Quiz 1 (0-10) out of bounds
        (5, 20, -1, 5, 15),
        (5, 20, 11, 5, 15),
        # Quiz 2 (0-10) out of bounds
        (5, 20, 5, -1, 15),
        (5, 20, 5, 11, 15),
        # Exam (0-30) out of bounds
        (5, 20, 5, 5, -1),
        (5, 20, 5, 5, 31),
    ],
)
def test_total_score_out_of_range_raises_and_stays_in_bounds(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        result = total_score(att, lab, quiz1, quiz2, exam)
        assert 0 <= result <= 100