import math
from typing import Union

# Vectors
class Vector:
    def __init__(self, data: list):
        self.vector = data

    @classmethod
    def random_values(cls, size: int, constant):
        first = cls.__new__(cls)
        first.vector = [i + constant for i in range(size)]
        return first
    
    @classmethod
    def zeroes(cls, size):
        first = cls.__new__(cls)
        first.vector = [0] * size
        return first
    
    @property
    def size(self):
        return len(self.vector)
    
    def __str__(self):
        return f"{self.vector}"

    def __add__(self, vector2: "Vector"):
        if self.size != vector2.size:
            raise ValueError("Sorry, you cannot add two vectors with different dimensions.")
        plus = [self.vector[i] + vector2.vector[i] for i in range(self.size)]
        result = Vector(plus)
        return result

    def subtraction(self, vector2):
        if self.size != vector2.size:
            raise ValueError("Sorry, you cannot subtract two vectors with different dimensions.")
        difference = [self.vector[i] - vector2.vector[i] for i in range(self.size)]
        result = Vector(difference)
        return result
    
    def __sub__(self, vector2):
        return self.subtraction(vector2)

    def scalar(self, scalar: float):
        scaled = [self.vector[i] * scalar for i in range(self.size)]
        result = Vector(scaled)
        return result
    
    def __mul__(self, other: float):
        if isinstance(other, int | float):
            return self.scalar(other)
        else:
            raise ValueError("Sorry it needs to be a scalar.")
        
    def __rmul__(self, other):
        return self.__mul__(other)

    def length(self):
        sum = 0
        for i in range(0, self.size):
            sum += self.vector[i] ** 2
        result = math.sqrt(sum)
        return result

    def dot_product(self, vector2: "Vector"):
        if self.vector is None:
            raise ValueError("self.vector is none")
        elif vector2.vector is None:
            raise ValueError("the vector2.vector parameter is none")
        if self.size != vector2.size:
            raise ValueError("Sorry, you cannot take the dot product of two vectors with different dimensions.")
        dot = 0
        for i in range(0, self.size):
            dot = dot + self.vector[i] * vector2.vector[i]
        return dot

    def cosine_similarity(self, vector2: "Vector"):
        dot = self.dot_product(vector2)
        if self.vector is None:
            raise ValueError("Sorry, those parameters do not exist.")
        if vector2.vector is None:
            raise ValueError("Sorry, those parameters do not exist.")
        if dot is None:
            raise ValueError("Sorry, those parameters do not exist.")
        cosine = (dot / (self.length() * vector2.length()))
        return cosine

class Matrix:
    def __init__(self, data: list[list]):
        if not isinstance(data, list):
            raise ValueError("Sorry, you need to give a list of lists.")
        if len(data) < 1:
            raise ValueError('The outer list is empty!')
        if not isinstance(data[0], list):
            raise ValueError("Sorry, you need to give a list of lists.")
        self.matrix = data

    @classmethod
    def random_values(cls, row, col, constant):
        if row < 1 or col < 1:
            raise ValueError("Sorry, the size parameters must be at least 1 in size.")
        first = cls.__new__(cls)
        first.matrix = [[i * constant for i in range(col)] for j in range(row)]
        return first
    
    @classmethod
    def matrix_zeroes(cls, row, col):
        if row < 1 or col < 1:
            raise ValueError("Sorry, the size parameters must be at least 1 in size.")
        first = cls.__new__(cls)
        first.matrix = [[0 for i in range(col)] for j in range(row)]
        return first
    
    @property
    def row(self):
        return len(self.matrix)
    
    @property
    def col(self):
        return len(self.matrix[0])
    
    def __str__(self):
        return f"{self.matrix}"

    def print_matrix(self):
        print("Matrix: ")
        for i in range(0, self.row):
            print(self.matrix[i])

    def matrix_vector(self: "Matrix", vector: Vector):
        if self.matrix is None:
            raise ValueError("Sorry those parameters do not exist.")
        if vector.vector is None:
            raise ValueError("Sorry those parameters do not exist.")
        result = Vector.zeroes(self.row)
        if self.col != vector.size:
            raise ValueError("Sorry the dimensions of the vector and matrix differ.")
        for i in range(0, self.row):
            for j in range(0, self.col):
                result.vector[i] = result.vector[i] + self.matrix[i][j] * vector.vector[j]
        return result

    def matrix_multiplication(self, matrix2: "Matrix"):
        if self.matrix is None or matrix2.matrix is None:
            raise ValueError("Sorry those parameters do not exist.")
        if self.col != matrix2.row:
            raise ValueError("Sorry, you cannot multiply matrices with these dimensions.")
        result = Matrix.random_values(self.row, matrix2.col, 0)
        for i in range(0, self.row):
            for j in range(0, matrix2.col):
                for k in range(0, self.col):
                    result.matrix[i][j] = result.matrix[i][j] + self.matrix[i][k] * matrix2.matrix[k][j]
        return result
    
    def __mul__(self, other: Union[Vector, "Matrix"]):
        if isinstance(other, Vector):
            return self.matrix_vector(other)
        elif isinstance(other, Matrix):
            return self.matrix_multiplication(other)
        else:
            raise ValueError("You have to multiply the matrices by vectors or other matrices.")


# Add try and exceptions here

if __name__ == "__main__":
    vector1 = Vector([1, 2, 3])
    print("Vector 1:", vector1.vector)
    vector2 = Vector([-2, -5, -8])
    print("Vector 2:", vector2.vector)
    vector3 = Vector([5, 10])
    print("Vector 3:", vector3.vector)
    try:
        print("Sum:", vector1 + vector2)
    except ValueError:
        print("Sorry, the addition failed due to different dimensions between vectors.")
    try:
        print("Difference:", vector1 - vector2)
    except ValueError:
        print("Sorry, the subtraction failed due to different dimensions between vectors.")
    print("Scaled 1: ", vector1 * -5)
    print("Scaled 2: ", vector2 * 3)
    print("Length of vector1:", vector1.length())
    print("Length of vector2:", vector2.length())
    try:
        print("Dot product:", vector1.dot_product(vector2))
    except ValueError:
        print("Sorry, the dot product function failed due to inadequate parameters.")
    try:
        print("Cosine similarity:", vector1.cosine_similarity(vector2))
    except ValueError:
        print("Sorry, the cosine similarity function failed due to inadequate parameters.")
    matrix1 = Matrix([[1, 2, 3], [4, 5, 6]])
    matrix2 = Matrix([[5, 10], [-1, -6], [9, 1]])
    matrix1.print_matrix()
    matrix2.print_matrix()
    try:
        print("Vector multiplied by a matrix:", matrix1 * vector1)
    except ValueError:
        print("Sorry, multiplying the matrix by the vector failed due to inadequate parameters.")
    try:
        mult = matrix1 * matrix2
        mult.print_matrix()
    except ValueError:
        print("Sorry, the matrix multiplication failed due to inadequate parameters.")
    try:
        print("Matrix multiplied by vector:", mult * vector3)
    except ValueError:
        print("Sorry, the multiplying the matrix by the vector failed due to inadequate parameters.")