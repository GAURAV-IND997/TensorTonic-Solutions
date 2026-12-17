import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    """
    Returns the Euclidean distance as a Python float.
    """
    # Write code here
    diff = np.array(x) - np.array(y)
    diff = diff**2
    sum = np.sum(diff)

    return sum**(0.5)