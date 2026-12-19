import math

def ncr(n: int, r: int):
    n_fact = math.factorial(n)
    n_k_fact = math.factorial(n-r)
    k_fact = math.factorial(r)

    return n_fact // (n_k_fact * k_fact)


def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    pmf = ncr(n, k) * (p**k) * ((1-p)**(n-k))

    cdf = 0
    for i in range(k+1):
        cdf += ncr(n, i) * (p**i) * ((1-p)**(n-i))

    return {
        "pmf": pmf,
        "cdf": cdf
    }