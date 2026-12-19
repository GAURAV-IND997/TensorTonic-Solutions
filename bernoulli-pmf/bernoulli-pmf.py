import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """
    # Write code here
    for i in range(len(x)):
        if x[i]:
            x[i] = p
        else:
            x[i] = 1-p

    mean = p
    var = p*(1-p)

    return {"pmf" : x, "mean" : mean, "variance" : var}
            