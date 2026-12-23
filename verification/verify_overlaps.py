"""Exhaustive likelihood checks for balanced cuts and one hidden mixed site."""

from fractions import Fraction as F
from itertools import combinations, product
from math import exp, expm1, log1p, prod

HALF = F(1, 2)


def covariance(a, b, lam):
    """Q covariance of the normalized one-block likelihood increments."""
    joint = lam ** len(a & b) * HALF ** len(a ^ b)
    return ((joint - HALF ** (len(a) + len(b))) /
            ((1 + HALF ** len(a)) * (1 + HALF ** len(b))))


def cut_overlap(a, b, sites, lam):
    # Multiply the two four-term likelihood expansions. Each term is a moment
    # of Y_U Y_V with exponents zero, one or two at each site.
    empty = frozenset()
    left = (empty, a, sites - a, sites)
    right = (empty, b, sites - b, sites)
    total = sum(lam ** len(u & v) * HALF ** len(u ^ v)
                for u in left for v in right)
    return total / (1 + HALF ** len(a))**4


def retained_haar_mass(row, r):
    """Sum full-sign Haar weights over all completions of an erased row."""
    n, lost = len(row), row.count(0)
    d = 2**n
    retained_rank = 3**row.count(1)
    parity = (-1)**row.count(-1)
    rank_sum = sum(3**fill.count(1) for fill in product((-1, 1), repeat=lost)
                   if prod(fill) == parity)
    probability = F(2 * retained_rank * rank_sum, d * (d + 1))
    return probability * r**(n-lost) * (1-r)**lost


def balanced_cuts(n):
    """Represent each unordered cut by the side containing site zero."""
    return [frozenset((0,) + c) for c in combinations(range(1, n), n//2 - 1)]


def records(n, r):
    """Enumerate all visible records under the maximally mixed reference Q."""
    sites = frozenset(range(n))
    cuts = balanced_cuts(n)
    q = {0: 1-r, 1: 3*r/4, -1: r/4}
    lam = (1 + 3*r) / 4
    kappa = 1 / (2*lam)
    for row in product(q, repeat=n):
        def block(a):
            y = prod(row[i] or HALF for i in a)
            return (1 + y) / (1 + HALF ** len(a))

        weight = prod(q[s] for s in row)
        balanced = [block(a) * block(sites - a) for a in cuts]
        isolated = [block(sites - {i}) for i in sites]
        full = block(sites)
        assert weight * full == retained_haar_mass(row, r)
        proxy = 1 + kappa * (full - 1)
        yield weight, balanced, isolated, full, proxy


def check(n, r):
    sites = frozenset(range(n))
    cuts = balanced_cuts(n)
    data = list(records(n, r))
    lam = (1 + 3*r) / 4
    kappa = 1 / (2*lam)
    assert sum(row[0] for row in data) == 1
    assert all(sum(w*x[j] for w, x, *_ in data) == 1 for j in range(len(cuts)))
    assert all(sum(w*y[i] for w, _, y, *_ in data) == 1 for i in sites)
    assert sum(w*f for w, _, _, f, _ in data) == 1

    # Fix the first cut by symmetry and check every possible relative distance.
    for j, a in enumerate(cuts):
        overlap = sum(w*x[0]*x[j] for w, x, *_ in data)
        assert overlap == cut_overlap(cuts[0], a, sites, lam)
        m, k = n//2, len(cuts[0] - a)
        u, h, q = HALF**m, lam**m, 1/(4*lam)
        expanded = (1 + 4*u + 2*u**2 + 2*h*(q**k + q**(m-k))
                    + 4*h*u + h**2)
        assert overlap == expanded / (1+u)**4

    a, b = sites - {0}, sites - {1}
    ff = covariance(sites, sites, lam)
    af = covariance(a, sites, lam)
    aa = covariance(a, a, lam)
    ab = covariance(a, b, lam)
    assert sum(w*(f-1)**2 for w, _, _, f, _ in data) == ff
    assert sum(w*(y[0]-1)*(f-1) for w, _, y, f, _ in data) == af
    assert sum(w*(y[0]-1)**2 for w, _, y, *_ in data) == aa
    assert sum(w*(y[0]-1)*(y[1]-1) for w, _, y, *_ in data) == ab

    if n != 4:
        return

    # Directly sum all 3**8 ordered records for T = 2. A fixed label is
    # averaged after multiplication. A fresh label reverses this order.
    pure = hidden = fresh = oracle = distance = F(0)
    for (w, x, y, _, u), (v, z, h, _, p) in product(data, repeat=2):
        cut_lr = sum(i*j for i, j in zip(x, z)) / len(cuts)
        fixed_lr = sum(i*j for i, j in zip(y, h)) / n
        fresh_lr = (sum(y)/n) * (sum(h)/n)
        pure += w*v * cut_lr**2
        hidden += w*v * fixed_lr**2
        fresh += w*v * fresh_lr**2
        oracle += w*v * (y[0]*h[0])**2
        distance += w*v * (fixed_lr - u*p)**2

    assert pure == sum(cut_overlap(cuts[0], a, sites, lam)**2
                       for a in cuts) / len(cuts)
    assert oracle == (1 + aa)**2
    assert hidden == (oracle + (n-1)*(1 + ab)**2) / n
    assert fresh == (1 + (aa + (n-1)*ab)/n)**2
    assert fresh < hidden < oracle
    assert distance == hidden - 2*(1 + kappa*af)**2 + (1 + kappa**2*ff)**2
    print(f"r = {r}   pure {float(pure):.6f}   fixed {float(hidden):.6f}"
          f"   fresh {float(fresh):.6f}   oracle {float(oracle):.6f}")


def scaling_table():
    """Evaluate exact finite-size moment formulas with floating-point logs."""
    lam = F(7, 10)  # r = 3/5
    kappa = 1 / (2*lam)
    print("r = 3/5   T nearest to lambda^(-n)")
    print("  n     fixed L2 error squared    oracle L2 error squared")
    for n in (4, 8, 16, 32, 64, 128):
        sites = frozenset(range(n))
        a, b = sites - {0}, sites - {1}
        trials = round(lam**(-n))

        def log_moment(u, v, scale=1):
            return trials * log1p(float(scale * covariance(u, v, lam)))

        diag = log_moment(a, a)
        off = log_moment(a, b)
        cross = log_moment(a, sites, kappa)
        proxy = log_moment(sites, sites, kappa**2)
        oracle = exp(cross) * (expm1(diag-cross) + expm1(proxy-cross))
        fixed = oracle / n + (1-1/n) * exp(cross) * (
            expm1(off-cross) + expm1(proxy-cross))
        print(f"{n:3}     {fixed:22.8f}    {oracle:23.8f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions remain active.")
    print("Second moments for n = 4 and T = 2")
    for retention in (F(2, 5), F(4, 5)):
        for size in (4, 6):
            check(size, retention)
    print("Exact likelihood overlaps passed.")
    scaling_table()
