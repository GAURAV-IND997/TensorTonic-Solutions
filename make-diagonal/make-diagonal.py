import numpy as np

def make_diagonal(v: list) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, N).
    """
    n = len(v)
    ans = []
    
    for i in range(n):
        a = []
        for j in range(n):
            if(i == j):
                a.append(v[i])
            else:
                a.append(0)
            
        ans.append(a)
    
    return ans