import numpy as np
from typing import Union

class LinAlgBase:
    def mult(self, other: Union["Vector_np", "Matrix_np"]):
        if not isinstance(other, (Vector_np, Matrix_np)):
            raise ValueError("Multiply it by a vector or a variable")
        else:
            return np.dot(self.data, other.data)

class Vector_np(LinAlgBase):
    def __init__(self, data: list):
        self.data = np.array(data)

    @property
    def size(self):
        return len(self.data)
    
    def __str__(self):
        return f"{self.data}"
    
    def __add__(self, other: "Vector_np"):
        if not isinstance(other, Vector_np):
            raise ValueError("Has to be a Vector")
        elif self.size != other.size:
            raise ValueError("Has to be the same size")
        else:
            return self.data + other.data
    
    def __sub__(self, other: "Vector_np"):
        if not isinstance(other, Vector_np):
            raise ValueError("Has to be a Vector")
        elif self.size != other.size:
            raise ValueError("Has to be the same size")
        else:
            return self.data - other.data
        
    def __mul__(self, other):
        if isinstance(other, int | float):
            return self.data * other
        else:
            raise ValueError("Needs to be a constant")
        
    def __rmul__(self, scalar: float):
        return self.__mul__(scalar)
    
    def length(self):
        return np.linalg.norm(self.data)
        
    def dot(self, vector2):
        return np.dot(self.data, vector2.data)
    
    def cosine(self, vector2):
        return np.dot(self.data, vector2.data) / (np.linalg.norm(self.data) * np.linalg.norm(vector2.data))


class Matrix_np(LinAlgBase):
    def __init__(self, data: list[list]):
        self.data = np.array(data)

    @property
    def row(self):
        return len(self.data)
    
    @property
    def col(self):
        return len(self.data[0])
    
    def __str__(self):
        return f"{self.data}"

    def __mul__(self, other):
        if isinstance(other, Vector_np):
            return self.mult(other)
        elif isinstance(other, Matrix_np):
            return self.mult(other)
        else:
            pass

    def __rmul__(self, other):
        if isinstance(other, Vector_np):
            return self.mult(other)
        elif isinstance(other, Matrix_np):
            return self.mult(other)
        else:
            pass

vector1 = Vector_np([1, 2, 3])
vector2 = Vector_np([3, 3, 3])
matrix1 = Matrix_np([[2, 4, 6], [5, 7, 9]])
matrix2 = Matrix_np([[5, 10], [1, 2], [3, 0]])
print(matrix1 * vector1)