import pytest
from hypothesis import given, settings, strategies as st

import calc

GRADES = ["A", "B", "C", "D", "F"]
LIMITS = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}

score = st.floats(min_value=0, max_value=100, allow_nan=False)
bad_score = st.one_of(
    st.floats(min_value=-1e6, max_value=-0.001, allow_nan=False),
    st.floats(min_value=100.001, max_value=1e6, allow_nan=False),
)
scores_list = st.lists(score, min_size=1, max_size=20)
gpa_value = st.floats(min_value=0, max_value=4, allow_nan=False)
credits = st.integers(min_value=0, max_value=40)
valid_args = st.fixed_dictionaries(
    {
        "att": st.floats(min_value=0, max_value=10, allow_nan=False),
        "lab": st.floats(min_value=0, max_value=40, allow_nan=False),
        "quiz1": st.floats(min_value=0, max_value=10, allow_nan=False),
        "quiz2": st.floats(min_value=0, max_value=10, allow_nan=False),
        "exam": st.floats(min_value=0, max_value=30, allow_nan=False),
    }
)


@given(s=score)
def test_letter_grade_in_valid_set(s):
    assert calc.letter_grade(s) in GRADES


@given(s=bad_score)
def test_letter_grade_out_of_range_raises(s):
    with pytest.raises(ValueError):
        calc.letter_grade(s)


@given(a=score, b=score)
def test_letter_grade_monotone(a, b):
    lo, hi = min(a, b), max(a, b)
    assert GRADES.index(calc.letter_grade(lo)) >= GRADES.index(calc.letter_grade(hi))


@given(scores=scores_list)
def test_gpa_in_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


@given(scores=scores_list, data=st.data())
def test_gpa_order_does_not_matter(scores, data):
    shuffled = data.draw(st.permutations(scores))
    assert calc.gpa(scores) == pytest.approx(calc.gpa(shuffled))


def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


@given(g=gpa_value, c=credits, v=st.booleans())
def test_scholarship_in_allowed_set(g, c, v):
    assert calc.scholarship(g, c, v) in {0, 50, 70, 100}


@given(g=gpa_value, c=credits)
def test_scholarship_violation_is_zero(g, c):
    assert calc.scholarship(g, c, True) == 0


@given(a=gpa_value, b=gpa_value, c=credits)
def test_scholarship_monotone_in_gpa(a, b, c):
    lo, hi = min(a, b), max(a, b)
    assert calc.scholarship(lo, c, False) <= calc.scholarship(hi, c, False)


@settings(max_examples=500)
@given(args=valid_args)
def test_total_score_valid_inputs_stay_in_0_100(args):
    assert 0 <= calc.total_score(**args) <= 100


@settings(max_examples=500)
@given(
    args=valid_args,
    name=st.sampled_from(list(LIMITS)),
    off=st.floats(min_value=0.001, max_value=50, allow_nan=False),
    below=st.booleans(),
)
def test_total_score_single_invalid_argument_raises(args, name, off, below):
    broken = dict(args)
    broken[name] = -off if below else LIMITS[name] + off
    with pytest.raises(ValueError):
        calc.total_score(**broken)