import pytest

from retrieval import dot_product, magnitude, cosine_similarity


def test_dot_product():
    assert dot_product([3, 4], [6, 8]) == 50


def test_magnitude():
    assert magnitude([3, 4]) == 5


def test_cosine_similarity_orthogonal():
    assert cosine_similarity([1, 0], [0, 1]) == 0


def test_cosine_similarity_opposite():
    assert cosine_similarity([1, 0], [-1, 0]) == -1


def test_cosine_similarity_same_direction_different_length():
    assert cosine_similarity([3, 4], [6, 8]) == pytest.approx(1.0)


def test_cosine_similarity_symmetric():
    a, b = ([3, 4], [1, 2])
    assert cosine_similarity(a, b) == pytest.approx(cosine_similarity(b, a))
