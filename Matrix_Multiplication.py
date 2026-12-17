def matrix_mul(A, B):
    if not A or not B or not A[0] or not B[0]:
        raise ValueError("Matrices must not be empty")

    rows = len(A)
    cols = len(B[0])
    common = len(A[0])

    if any(len(row) != common for row in A):
        raise ValueError("Invalid matrix A")

    if any(len(row) != cols for row in B):
        raise ValueError("Invalid matrix B")

    if common != len(B):
        raise ValueError("Matrix sizes do not match")

    C = [[0 for j in range(cols)] for i in range(rows)]

    for i in range(rows):
        for j in range(cols):
            for k in range(common):
                C[i][j] += A[i][k] * B[k][j]

    return C


A = [
    [1, 2, 3],
    [4, 5, 6]
]

B = [
    [7, 8],
    [9, 10],
    [11, 12]
]

C = matrix_mul(A, B)

for row in C:
    print(row)