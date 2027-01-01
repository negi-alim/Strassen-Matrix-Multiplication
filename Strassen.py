
import numpy as np


def strassen(matrix_a, matrix_b):
    n = matrix_a.shape[0]

    if n == 1:
        return matrix_a * matrix_b

    mid = n // 2

    # Divide matrix A into four submatrices
    A11 = matrix_a[:mid, :mid]
    A12 = matrix_a[:mid, mid:]
    A21 = matrix_a[mid:, :mid]
    A22 = matrix_a[mid:, mid:]

    # Divide matrix B into four submatrices
    B11 = matrix_b[:mid, :mid]
    B12 = matrix_b[:mid, mid:]
    B21 = matrix_b[mid:, :mid]
    B22 = matrix_b[mid:, mid:]

    # Calculate the seven intermediate products
    M1 = strassen(A11 + A22, B11 + B22)
    M2 = strassen(A21 + A22, B11)
    M3 = strassen(A11, B12 - B22)
    M4 = strassen(A22, B21 - B11)
    M5 = strassen(A11 + A12, B22)
    M6 = strassen(A21 - A11, B11 + B12)
    M7 = strassen(A12 - A22, B21 + B22)

    # Combine the intermediate products to form the result submatrices
    C11 = M1 + M4 - M5 + M7
    C12 = M3 + M5
    C21 = M2 + M4
    C22 = M1 - M2 + M3 + M6

    # Assemble the four submatrices into the final matrix
    result = np.zeros((n, n))
    result[:mid, :mid] = C11
    result[:mid, mid:] = C12
    result[mid:, :mid] = C21
    result[mid:, mid:] = C22

    return result


def pad_matrix(matrix):
    n = matrix.shape[0]

    # Find the next power of two
    next_power_of_two = 1 << (n - 1).bit_length()

    # Create a zero-padded square matrix
    padded_matrix = np.zeros((next_power_of_two, next_power_of_two))
    padded_matrix[:n, :n] = matrix

    return padded_matrix


def strassen_matrix_multiplication(matrix_a, matrix_b):
    # Pad both matrices to suitable dimensions
    padded_a = pad_matrix(matrix_a)
    padded_b = pad_matrix(matrix_b)

    # Perform Strassen matrix multiplication
    result = strassen(padded_a, padded_b)

    # Remove the extra padded rows and columns
    return result[:matrix_a.shape[0], :matrix_b.shape[1]]


# Example: Multiplication of two 4x4 matrices
A = np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
    [13, 14, 15, 16]
])

B = np.array([
    [16, 15, 14, 13],
    [12, 11, 10, 9],
    [8, 7, 6, 5],
    [4, 3, 2, 1]
])

result = strassen_matrix_multiplication(A, B)

print("Strassen Matrix Multiplication Result:")
print(result)
