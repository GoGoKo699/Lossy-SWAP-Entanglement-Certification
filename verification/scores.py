"""Scores for local SWAP records. Use zero for a missing sign."""

from itertools import combinations
from math import sqrt

import numpy as np


def parameters(r):
    """Select a screen weight strictly inside both admissible bounds."""
    if not 1/3 < r < 1:
        raise ValueError("The retention probability must lie between 1/3 and 1.")
    lam = (1 + 3*r) / 4
    t = (1-r) / (1 + 3*r)
    gap = r * (1/lam - 1)
    root = gap / (sqrt(r*r + gap) + r)
    b = (t + min(root, 1/3)) / 2
    return lam, t, b


def scores(records, r):
    """Return arrays of per-shot Y values and estimates of A(b).

    The first return value maps a tuple of zero-based site indices to Y_S.
    The empty subset has score one. This exhaustive routine uses O(T 2**n)
    memory and is intended for small arrays.
    """
    _, _, b = parameters(r)
    rows = np.asarray(records)
    if rows.ndim != 2 or rows.size == 0 or not np.isin(rows, (-1, 0, 1)).all():
        raise ValueError("Supply a nonempty rectangular array of -1, 0 and 1.")
    rows = rows.astype(float)
    observed = rows != 0
    u = np.where(observed, rows, 0.5)
    a_hat = np.prod(np.where(observed, 1 + (b/r)*(2*rows-1), 1), axis=1)
    trials, n = rows.shape
    y = {(): np.ones(trials)}
    for length in range(1, n+1):
        for sites in combinations(range(n), length):
            y[sites] = y[sites[:-1]] * u[:, sites[-1]]
    return y, a_hat


def example():
    r = 0.6
    records = [[ 1,  1, 0,  1],
               [-1, -1, 1,  1],
               [ 0,  1, 0, -1],
               [ 0,  0, 0,  0]]
    lam, t, b = parameters(r)
    y, a_hat = scores(records, r)
    all_sites = tuple(range(len(records[0])))
    total = y[all_sites]
    z = total.sum() / sqrt(len(total) * lam**len(all_sites))
    print("Per-shot global scores", total)
    print("Per-shot scores on sites 0 and 2", y[(0, 2)])
    print(f"Estimated A({b:.4f}) = {a_hat.mean():.6f}")
    print(f"Estimated global C({t:.4f}) = {total.mean()/lam**len(all_sites):.6f}")
    print(f"Scaled global sum = {z:.6f}")


if __name__ == "__main__":
    example()
