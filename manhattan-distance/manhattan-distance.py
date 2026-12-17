import numpy as np

def manhattan_distance(x: list, y: list) -> float:
    """
    Returns the Manhattan distance as a Python float.
    """
    diff = np.array(x) - np.array(y)
    diff = abs(diff)

    return np.sum(diff)