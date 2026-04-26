def matrix_mul(A, B):
    result = []
    num_rowsA = len(A) # number of rows of A
    num_colsA = len(A[0]) # number of cols of A
    num_colsB = len(B[0]) # number of cols of B
    for i in range(num_rowsA):
        result.append([])
        for j in range(num_colsB):
            result[i].append(0)
            for k in range(num_colsA):
                result[i][j] += A[i][k] * B[k][j]
    return result
