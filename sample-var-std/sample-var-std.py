import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    n = len(x)
    x = np.array(x)
    mean = np.mean(x)
    x = (x-mean)**2
    sum = np.sum(x)
    var = sum/(n-1)
    std = var**(0.5)

    return {"variance" : var, "standard_deviation" : std}