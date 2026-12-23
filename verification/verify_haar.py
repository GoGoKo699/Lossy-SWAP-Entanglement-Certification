"""Exact two-copy and four-copy contractions for a Haar pure state."""

from fractions import Fraction
from itertools import permutations, product
from math import comb, prod


def cycles(perm):
    """A permutation operator on qubits has trace 2**cycles(perm)."""
    unseen = set(range(len(perm)))
    count = 0
    while unseen:
        i = min(unseen)
        count += 1
        while i in unseen:
            unseen.remove(i)
            i = perm[i]
    return count


def local_trace(signs, perm):
    """Contract a sign projector on each successive pair with one permutation."""
    pairs = len(perm) // 2
    numerator = 0
    for swaps in product((0, 1), repeat=pairs):
        # Expand each (I + sign * SWAP) / 2 before composing permutations.
        composed = [perm[i ^ swaps[i // 2]] for i in range(len(perm))]
        phase = prod(s for s, used in zip(signs, swaps) if used)
        numerator += phase * 2 ** cycles(composed)
    return Fraction(numerator, 2**pairs)


def trace_table(copies):
    return [(local_trace((-1,)*(copies//2), p), local_trace((1,)*(copies//2), p))
            for p in permutations(range(copies))]


def check_joint_laws():
    """Compare two uses of one Haar draw with two independent Haar draws."""
    table = [{pair: local_trace(pair, perm)
              for pair in product((-1, 1), repeat=2)}
             for perm in permutations(range(4))]
    print("sites   TV between shared and fresh Haar draws for two trials")
    for n in range(1, 6):
        d = 2**n
        signs = list(product((-1, 1), repeat=n))
        mean = {x: Fraction(2 * 3**x.count(1), d*(d+1)) if prod(x) == 1 else Fraction(0)
                for x in signs}
        tv = Fraction(0)
        for x in signs:
            marginal = Fraction(0)
            for y in signs:
                # Both records share one state, hence one S4 permutation.
                shared = sum(prod(row[pair] for pair in zip(x, y))
                             for row in table) / prod(range(d, d+4))
                assert shared >= 0
                marginal += shared
                tv += abs(shared - mean[x]*mean[y]) / 2
            assert marginal == mean[x]
        assert (tv == 0) == (n == 1)
        assert tv**2 <= Fraction(d-2, (d+2)*(d+3))
        print(f"{n:5}   {tv}")


def check():
    two, four = trace_table(2), trace_table(4)
    print("sites   mean chi-squared   relative variance of all minus")
    for n in range(1, 13):
        d = 2**n
        mass = Fraction(0)
        chi = Fraction(0)
        relative = "zero mass"
        for j in range(n + 1):
            # All sign patterns with j minus signs have identical Haar moments.
            rank = 3 ** (n - j)
            first = sum(x**j * y**(n-j) for x, y in two) / (d * (d+1))
            second = sum(x**j * y**(n-j) for x, y in four) / prod(range(d, d+4))
            if j % 2:
                assert first == second == 0
                continue
            assert first == Fraction(2 * rank, d * (d+1))
            expected = 4 * rank**2 + 4 * rank + Fraction(16 * rank**2, d)
            assert second == expected / prod(range(d, d+4))
            mass += comb(n, j) * first
            chi += comb(n, j) * (second - first**2) / first
            if j == n:
                relative = second / first**2 - 1
                assert relative == Fraction(d - 1, d + 3)
        assert mass == 1
        assert chi == Fraction(d - 2, (d+2) * (d+3))
        print(f"{n:5}   {str(chi):>16}   {relative}")
    check_joint_laws()
    print("Exact Haar contractions passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions remain active.")
    check()
