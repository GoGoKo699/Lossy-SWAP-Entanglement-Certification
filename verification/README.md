# Finite checks for lossy SWAP records

Run these commands from the repository root with Python 3.10 or later.
The first two checks use only the standard library. The last two commands
also need NumPy. Install NumPy with `python -m pip install numpy` if needed.
Keep Python assertions enabled.

```sh
cd verification
python -B verify_haar.py
python -B verify_overlaps.py
python -B verify_records.py
python -B scores.py
```

Each verification script prints a success line or stops on a failed check.
The examples below use attempted pairs as trials, including pairs with
no retained signs. These finite sums check identities used in the proofs.
The large-system error guarantees require the separate limiting arguments.

## One fixed Haar state

[verify_haar.py](verify_haar.py) evaluates traces by counting permutation
cycles. It sums both two-copy permutations and all 24 four-copy permutations
with rational arithmetic. For blocks of 1 through 12 qubits it checks the
first two moments of every full-sign probability, grouping patterns by
their number of minus signs. With $`d=2^n`$ it verifies

```math
\mathbb E_\psi\chi^2(P_\psi\Vert\overline P)
=\frac{d-2}{(d+2)(d+3)}.
```

At four qubits this mean is $`7/171`$, even though the relative variance
of the all-minus probability is $`15/19`$. Small average discrepancy
can coexist with large relative errors on rare patterns.

The script also enumerates every ordered pair of full-sign records for
1 through 5 qubits. It computes the actual law for one Haar state used
twice, verifies its marginals and compares it with two fresh Haar draws.
At four qubits the total variation distance is $`159/43928`$.

## Where to average the hidden label

[verify_overlaps.py](verify_overlaps.py) works with the one-record Haar
mean law on each random block. The preceding two-trial calculation
quantifies this approximation before erasure.

For $`n=4,6`$ and $`r=2/5,4/5`$, the script sums over all
$`3^n`$ visible records under the maximally mixed reference law
$`Q`$. For each record it recovers the masked Haar law independently
by summing full-sign weights over all completions. It also checks the
four-term balanced-cut expansion,
every possible overlap with a reference cut, and the four covariances
between full and one-site-deleted blocks.

At four sites it sums directly over all 6,561 ordered pairs of visible
records. Let $`L_i`$ denote the likelihood for a maximally mixed site
$`i`$ and a Haar block on the remaining sites. With a hidden site
fixed over both shots, the likelihood is

```math
\frac1n\sum_i L_i(x_1)L_i(x_2).
```

Resampling the site on each shot gives a product of two averages.
An oracle that reveals the site allows a single known index in both factors.
The second moments under $`Q^{\otimes 2}`$ distinguish the three cases.

| Retention | Fixed hidden site | Fresh site | Revealed site |
| --- | ---: | ---: | ---: |
| 0.4 | 1.135899 | 1.134935 | 1.252410 |
| 0.8 | 1.500653 | 1.478656 | 2.169402 |

The final table evaluates finite moment formulas with floating-point logs
at $`r=3/5`$ and $`T`$ nearest to $`\lambda^{-n}`$. Each column gives
the squared $`L^2(Q^{\otimes T})`$ distance to the same proxy likelihood

```math
\prod_{j=1}^T\big(1+\kappa v_{[n]}(x_j)\big),
\qquad v_{[n]}=\frac{Y_{[n]}-2^{-n}}{1+2^{-n}}.
```

For 128 sites the distances squared are about 0.01959 with a fixed
hidden site and 2.50710 with a revealed site.

## Pauli sums and signed axes

[verify_records.py](verify_records.py) uses NumPy with absolute tolerance
$`10^{-11}`$ and random seed 74497. It generates pure and full-rank
states on 1 through 5 qubits and tests retention probabilities
0.40, 0.55, 0.80 and 0.95. Two further states combine a maximally mixed
qubit with a Bell pair, first in one position and then in a mixture
over two different product cuts.

For every visible record the script expands the observed SWAP projectors
using purities from partial traces. It checks normalization, the mean,
second moment and absolute third moment of each score, the Pauli sums
for every nonempty marginal, and the mean and second-moment bound of
the screen for $`A(b)`$. Direct Pauli contractions give an independent
value for each normalized score mean. The first Bell example has
$`C(t)`$ about 1.112 at $`r=0.4`$, so a large global score alone
does not exclude biseparability.

For three qubits it sums over all 216 signed-axis choices on a mixed
product-cut example, a maximally mixed state and a random full-rank state.
It checks every Gram entry through degree two, the matrix coefficients and
the bound by the largest Gram eigenvalue in the weighted Bessel inequality.

## Score a small array

[scores.py](scores.py) accepts one row per attempted pair. Use signs
$`+1,-1`$ and encode erasure by zero. Site indices start at zero.
The function returns one vector per subset and the per-shot screen
statistic. Its memory cost is $`O(T2^n)`$.

```python
from scores import scores

records = [[1, 1, 0, 1], [-1, -1, 1, 1], [0, 1, 0, -1], [0, 0, 0, 0]]
y, screen = scores(records, r=0.6)
print(y[(0, 1, 2, 3)])  # [0.5, 1.0, -0.25, 0.0625]
```

Each erased site contributes one half to the product. The all-erased
row therefore contributes $`1/16`$. This example illustrates the
statistics only. It makes no certification decision on four trials.
