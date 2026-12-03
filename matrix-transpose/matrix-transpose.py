import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    row = len(A)
    col = len(A[0])

    ans = []
    for i in range(col):
        a = []
        for j in range(row):
            a.append(A[j][i])

        ans.append(a)

    return np.array(ans)
