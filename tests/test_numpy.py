import pytest
import math
import sys
from pathlib import Path

# Add the project root to Python's path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from vectors import Vector, Matrix
from vectors_np import Vector_np, Matrix_np

@pytest.fixture
def vector1():
    return Vector([1, 2, 3])

@pytest.fixture
def vector2():
    return Vector([-5, 10, -15])

@pytest.fixture
def vector3():
    return Vector([8, 2])

@pytest.fixture
def matrix1():
    return Matrix([[1, 2], [3, 4], [5, 6]])

@pytest.fixture
def matrix2():
    return Matrix([[5, 3, 1], [-2, 0, -5]])

@pytest.fixture
def matrix3():
    return Matrix([[5, 3, 1], [-2, 0, -5], [0, 3, 9]])

@pytest.fixture
def vector_np1():
    return Vector_np([1, 2, 3])

@pytest.fixture
def vector_np2():
    return Vector_np([-5, 10, -15])

@pytest.fixture
def vector_np3():
    return Vector_np([8, 2])

@pytest.fixture
def matrix_np1():
    return Matrix_np([[1, 2], [3, 4], [5, 6]])

@pytest.fixture
def matrix_np2():
    return Matrix_np([[5, 3, 1], [-2, 0, -5]])

@pytest.fixture
def matrix_np3():
    return Matrix_np([[5, 3, 1], [-2, 0, -5], [0, 3, 9]])

# Testing the functions
def test_addition(vector1, vector2, vector_np1, vector_np2):
    result = vector1 + vector2
    result_np = vector_np1 + vector_np2
    assert (result.vector == result_np).all()

def test_subtraction(vector1, vector2, vector_np1, vector_np2):
    result = vector1 - vector2
    result_np = vector_np1 - vector_np2
    assert (result.vector == result_np).all()

def test_scalar(vector3, vector_np3):
    result = vector3 * 5
    result_np = vector_np3 * 5
    assert (result.vector == result_np).all()

def test_length(vector1, vector_np1):
    result = vector1.length()
    result_np = vector_np1.length()
    assert result == result_np

def test_dot(vector2, vector1, vector_np2, vector_np1):
    result = vector1.dot_product(vector2)
    result_np = vector_np1.dot(vector_np2)
    assert result == result_np

def test_cos(vector1, vector2, vector_np1, vector_np2):
    result = vector1.cosine_similarity(vector2)
    result_np = vector_np1.cosine(vector_np2)
    assert result == result_np

def test_mult(vector3, matrix1, vector_np3, matrix_np1, matrix2, matrix_np2):
    result = matrix1 * vector3
    result_np = matrix_np1 * vector_np3
    matrix_result = matrix1 * matrix2
    matrix_result_np = matrix_np1 * matrix_np2
    assert (result.vector == result_np).all()
    assert (matrix_result.matrix == matrix_result_np).all()