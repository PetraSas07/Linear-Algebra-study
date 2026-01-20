import pytest
import sys
import math
from pathlib import Path

# Add the project root to Python's path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))
from vectors import Vector, Matrix

# 0. a vektor hossza egy külön változóban van most tárolva... mire jó a struct? OOP
# 1. összeadás
# 2. skalárral való szorzás
# 3. kivonás
# 4. vektor hossza
# 5. dot product
# 6. cosine similarity
# 7. mátrixszal való szorzás Ax=b
# 8. 2 mátrixszal való szorzás ABx=c
# 9. Az init legyen a from_list és az init vice versa
# 10. Mátrix from_list
# 11. self.size legyen property, ami mindig az aktuális vektor méretet adja vissza (nem length, hanem len(self.vector))
# 12. self.size mátrixra ugyanúgy property
# 13. Operation overload

# Using fixture here
@pytest.fixture
def vector1():
    return Vector([1, 2, 3])

@pytest.fixture
def vector2():
    return Vector([-5, 10, -15])

@pytest.fixture
def vector3():
    return Vector([8, 2])

def test_random_values():
    assert Vector.random_values(3, 2).vector == [2, 3, 4]

def test_zeroes():
    assert Vector.zeroes(4).vector == [0, 0, 0, 0]

def test_size(vector1, vector3):
    assert vector1.size == 3
    assert vector3.size == 2

def test_vector_addition(vector1, vector2):
    result = vector1 + vector2
    assert result.vector == [-4, 12, -12]

def test_adding_different_dimension_vectors(vector1, vector3):
    with pytest.raises(ValueError):
        vector1 + vector3

def test_subtraction(vector1, vector2):
    assert vector1.subtraction(vector2).vector == [6, -8, 18]
    
def test_subtraction_error(vector1, vector3):
    with pytest.raises(ValueError):
        vector1 - vector3

def test_scalar(vector1, vector3):
    assert vector1.scalar(3).vector == [3, 6, 9]
    assert vector3.scalar(-2).vector == [-16, -4]

def test_length(vector1, vector3):
    assert vector1.length() == math.sqrt(14)
    assert vector3.length() == math.sqrt(68)