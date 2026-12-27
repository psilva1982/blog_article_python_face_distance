import math

import pytest

from doorman.euclid import euclidean


def test_the_triangle_from_school():
    assert euclidean([0, 0], [3, 4]) == 5


def test_three_dimensions():
    assert euclidean([0, 0, 0], [2, 3, 6]) == 7


def test_128_dimensions_agree_with_the_standard_library():
    a = [math.sin(i) for i in range(128)]
    b = [math.cos(i) for i in range(128)]
    assert euclidean(a, b) == pytest.approx(math.dist(a, b))


def test_the_order_does_not_matter():
    assert euclidean([1, 2], [4, 6]) == euclidean([4, 6], [1, 2])


def test_refuses_points_from_different_spaces():
    with pytest.raises(ValueError):
        euclidean([1, 2], [1, 2, 3])
