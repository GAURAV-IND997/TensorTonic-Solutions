from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    x = np.array(x)
    mean = np.mean(x)
    median = np.median(x)
    freq = Counter(x)
    mode = freq.most_common(1)[0][0]

    return {"mean" : mean, "median" : median, "mode" : mode}