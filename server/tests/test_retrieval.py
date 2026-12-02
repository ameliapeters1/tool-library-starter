import pytest

from retrieval import dot_product, magnitude, cosine_similarity

def test_dot_product():
    assert dot_product([3,4], [6,8]) == 50

def test_magnitude():
    assert magnitude([3,4]) == 5

def test_cosine_similarity_perpendicular_vectors():
    assert cosine_similarity([1,0], [0, 1]) == pytest.approx(0.0)

def test_cosine_similarity_opposite_vectors():
    assert cosine_similarity([1, 0], [-1,0]) == pytest.approx(-1.0)

def test_cosine_similarity_same_direction():
    assert cosine_similarity([3, 4], [6,8]) == pytest.approx(1.0)

def test_cosine_similarity_is_symmetric():
    a = [1, 2]
    b = [3, 4]

    assert cosine_similarity(a, b) == cosine_similarity(b, a)