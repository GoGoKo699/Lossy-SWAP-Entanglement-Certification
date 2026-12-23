"""Check score identities by tracing out sites and summing all visible records."""

from functools import lru_cache, reduce
from itertools import combinations, product

import numpy as np

from scores import parameters, scores

TOL = 1e-11
PAULI = (np.eye(2), np.array([[0, 1], [1, 0]]),
         np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]))


def equal(x, y):
    np.testing.assert_allclose(x, y, atol=TOL, rtol=0)


def random_state(n, rank, rng):
    shape = (2**n, rank)
    z = rng.normal(size=shape) + 1j*rng.normal(size=shape)
    rho = z @ z.conj().T
    return rho / np.trace(rho)


def marginal(rho, n, keep):
    rest = tuple(i for i in range(n) if i not in keep)
    order = keep + rest
    dim, env = 2**len(keep), 2**len(rest)
    tensor = rho.reshape((2,)*(2*n)).transpose(order + tuple(i+n for i in order))
    return np.trace(tensor.reshape(dim, env, dim, env), axis1=1, axis2=3)


@lru_cache(maxsize=None)
def strings(n):
    return [(digits, reduce(np.kron, (PAULI[i] for i in digits)))
            for digits in product(range(4), repeat=n)]


def enumerators(rho, n):
    """Independent Pauli sums binned by weight, including the identity."""
    a = np.zeros(n+1)
    c = np.zeros(n+1)
    for digits, p in strings(n):
        weight = n - digits.count(0)
        z = rho @ p
        a[weight] += np.trace(z).real**2
        c[weight] += np.einsum("ij,ji->", z, z).real
    return a, c


def record_law(rows, purities, r):
    # Expand the observed sign projectors only. Terms touching erased sites
    # vanish because their corresponding entries in rows are zero.
    terms = np.zeros(len(rows))
    for sites, purity in purities.items():
        terms += purity * np.prod(rows[:, sites], axis=1)
    counts = np.count_nonzero(rows, axis=1)
    law = terms * (r/2)**counts * (1-r)**(rows.shape[1]-counts)
    equal(law.sum(), 1)
    assert np.min(law) >= -TOL
    return law


def check_state(rho, n):
    rows = np.array(list(product((-1, 0, 1), repeat=n)))
    subsets = [a for j in range(n+1) for a in combinations(range(n), j)]
    reduced = {a: marginal(rho, n, a) for a in subsets}
    purities = {a: np.trace(u @ u).real for a, u in reduced.items()}
    coeffs = {a: enumerators(reduced[a], len(a)) for a in subsets if a}
    full = tuple(range(n))
    a, c = coeffs[full]
    results = []
    for r in (0.4, 0.55, 0.8, 0.95):
        lam, t, b = parameters(r)
        bound = 1 + 2*b + b*b/r
        assert t < b < min(1/3, r) and bound < 1/lam
        prob = record_law(rows, purities, r)
        y, a_hat = scores(rows, r)
        powers = b ** np.arange(n+1)
        equal(prob @ a_hat, a @ powers)
        assert prob @ (a_hat**2) <= bound**n + TOL
        assert c @ powers <= a @ powers + TOL
        equal(prob @ np.prod(rows, axis=1), r**n * purities[full])

        for sites, values in y.items():
            size = len(sites)
            equal(prob @ (values**2), lam**size)
            equal(prob @ (np.abs(values)**3), (r + (1-r)/8)**size)
            if sites:
                expected = coeffs[sites][1] @ (t ** np.arange(size+1))
                equal(prob @ values / lam**size, expected)
        results.append(prob @ y[full] / lam**n)
    return results


def check_frame(rho, n, degree):
    """Compute the signed-axis Gram matrix and vector coefficients directly."""
    eigenvalues, vectors = np.linalg.eigh(rho)
    root = (vectors * np.sqrt(np.maximum(eigenvalues, 0))) @ vectors.conj().T
    chosen = [(digits, root @ p @ root) for digits, p in strings(n)
              if n - digits.count(0) <= degree]
    gram = np.zeros((len(chosen), len(chosen)))
    coeff = np.zeros((len(chosen), 2**n, 2**n), dtype=complex)
    for axes in product((-3, -2, -1, 1, 2, 3), repeat=n):
        local = [PAULI[0] + np.sign(i)*PAULI[abs(i)] for i in axes]
        f = root @ reduce(np.kron, local) @ root / 6**n
        h = np.array([np.prod([np.sqrt(3)*np.sign(i) if abs(i) == j else 0
                               for i, j in zip(axes, digits) if j])
                      for digits, _ in chosen])
        gram += np.trace(f).real * np.outer(h, h)
        # The trace weight cancels the normalization of F even at zero mass.
        coeff += h[:, None, None] * f
    predicted = np.array([u * 3**(-(n - digits.count(0))/2)
                          for digits, u in chosen])
    equal(coeff, predicted)
    # Incompatible axes have disjoint support under the signed-axis law.
    matrices = dict(strings(n))
    gram_formula = np.zeros_like(gram)
    for i, (left, _) in enumerate(chosen):
        for j, (right, _) in enumerate(chosen):
            if any(x and y and x != y for x, y in zip(left, right)):
                continue
            digits = tuple(x ^ y for x, y in zip(left, right))
            weight = n - digits.count(0)
            value = np.trace(rho @ matrices[digits]).real
            gram_formula[i, j] = 3**(-weight/2) * value
    equal(gram, gram_formula)
    equal(np.diag(gram), 1)
    lhs = np.linalg.norm(coeff)**2
    c = enumerators(rho, n)[1]
    equal(lhs, sum(c[w]/3**w for w in range(degree+1)))
    assert lhs <= np.linalg.eigvalsh(gram)[-1] + TOL


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions remain active.")
    rng = np.random.default_rng(74497)
    for size in range(1, 6):
        for rank in (1, 2**size):
            check_state(random_state(size, rank, rng), size)

    bell = np.array([1, 0, 0, 1]) / np.sqrt(2)
    pair = np.outer(bell, bell)
    isolated = np.kron(PAULI[0]/2, pair)
    result = check_state(isolated, 3)
    print("C(t) for I/2 times a Bell pair at r = 0.40, 0.55, 0.80, 0.95")
    print("  ".join(f"{x:.9f}" for x in result))

    # The two terms are product across different cuts.
    mixed = (isolated + np.kron(pair, PAULI[0]/2)) / 2
    check_state(mixed, 3)
    for state in (mixed, np.eye(8)/8, random_state(3, 8, rng)):
        check_frame(state, 3, 2)
    print("Record, Pauli and signed-axis checks passed.")
