import pytest

from evals.agreement import cohen_kappa, weighted_kappa


def test_cohen_example_from_the_docstring():
    assert cohen_kappa([1, 1, 0, 0], [1, 0, 0, 0]) == pytest.approx(0.5)


def test_cohen_textbook():
    # both yes 20, only A yes 5, only B yes 10, both no 15 → po 0.7, pe 0.5
    a = [1] * 20 + [1] * 5 + [0] * 10 + [0] * 15
    b = [1] * 20 + [0] * 5 + [1] * 10 + [0] * 15
    assert cohen_kappa(a, b) == pytest.approx(0.4)


def test_cohen_three_marks():
    assert cohen_kappa([0, 1, 2, 2, 1, 0], [0, 1, 2, 1, 1, 0]) == pytest.approx(0.75)


def test_cohen_lazy_judge_is_worth_nothing():
    human, lazy = [0] * 4 + [1] * 26, [1] * 30
    assert sum(x == y for x, y in zip(human, lazy)) / 30 > 0.86
    assert cohen_kappa(human, lazy) == pytest.approx(0.0)


def test_cohen_can_be_negative():
    assert cohen_kappa([0, 1, 0, 1], [1, 0, 1, 0]) == pytest.approx(-1.0)


def test_cohen_same_single_mark_does_not_crash():
    assert cohen_kappa([1, 1, 1], [1, 1, 1]) == 1.0


def test_weighted_kappa_forgives_near_misses():
    human = [0, 1, 2, 0, 1, 2]
    near, far = [0, 1, 1, 0, 1, 2], [0, 1, 0, 0, 1, 2]
    assert weighted_kappa(human, human) == 1.0
    assert 1 > weighted_kappa(human, near) > weighted_kappa(human, far)
