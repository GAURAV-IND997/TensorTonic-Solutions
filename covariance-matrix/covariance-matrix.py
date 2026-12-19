import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    x = np.array(X)

    return np.atleast_2d(np.cov(x, rowvar=False))