import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    product = np.dot(a, b)
    magitude = np.linalg.norm(a) * np.linalg.norm(b)

    if magitude == 0:
        return 0
    
    return product / magitude