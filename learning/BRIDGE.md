# From a symmetric state to a statistical test

Start with the [two-qubit example](../science/README.md). Each copy of a Bell pair is entangled internally. Exchanging two complete copies still leaves them unchanged. This symmetry is the entry point to both proofs.

## One source for the shared calculation

Use Aram W. Harrow, [*The Church of the Symmetric Subspace*](https://arxiv.org/abs/1308.6595), arXiv:1308.6595v1. Read Section 1 through [Proposition 6, equation (7), pages 5–6](https://arxiv.org/pdf/1308.6595#page=5). The review explains the permutation average and why trace normalization fixes the coefficient. These ingredients let us study a reused random state with just two moment orders.

| In the review | In the experiment |
|---|---|
| $`d`$, dimension of one vector space | $`2^k`$ for a block of $`k`$ qubits |
| $`n`$, number of tensor factors | $`j=2`$ or $`4`$ copies of that block. Here $`n`$ counts qubits in the full register. |
| $`\varphi`$, a uniformly random pure projector | $`\psi`$, drawn once from the complex unit sphere and reused |
| $`P_d(\pi)`$, a permutation operator | $`W_\pi`$, permuting complete copies of the block |

Increasing the register size changes the dimension in the moment formula. Repeating the detector increases the number of records. The proof controls those records through a bound on the fluctuations of one probability.

## Two copies give the mean

For [M01–M08](MILESTONES.md), use the identity permutation and the transposition in equation (7). They give

```math
\mathbb E_\psi[\psi^{\otimes2}]
=\frac{I+F}{d(d+1)}.
```

Here $`F`$ exchanges the two blocks. On a string of local signs its eigenvalue is their product. If the product is negative, the two terms cancel. If positive, the probability equals twice the dimension of that sign sector divided by $`d(d+1)`$.

For two qubits $`d=4`$. The $`(+,+)`$ sector has dimension nine and $`(-,-)`$ has dimension one. Thus the Haar mean probabilities are $`9/10`$ and $`1/10`$. The [Bell-pair example](../science/README.md) gave $`3/4`$ and $`1/4`$ for one particular state. Both examples obey the same parity rule.

If the second sign is erased and the first is retained, the reference assigns probability $`1/4`$ to seeing a minus. The Haar mean assigns $`1/10`$. The likelihood ratio $`2/5`$ agrees with the score calculation $`(1-1/2)/(1+1/4)`$. This is the step from the review to [masked evidence](../science/records.md).

## Four copies justify repetition

For M09–M15, ask what happens if a random state favors a particular record. That preference persists across trials. Squaring the conditional probability uses the same projector four times. Equation (7) now has 24 terms. Four keep the pairs in place, four exchange them and sixteen mix them. The [contraction and total variation bound](../science/records.md) turn these terms into a weighted error small enough for $`T=o(2^k)`$. The [cycle-counting check](../verification/verify_haar.py) computes the same moments by a different route.

At the pure threshold the smallest random block in the lower bound has $`k=n/2`$. At the mixed threshold it has $`k=n-1`$. Both reductions work because $`2\lambda\gt1`$. Replacing the fixed state by its average without checking these scales could change the experiment.

## Where the two arguments diverge

- **M16–M21.** In the [pure proof](../science/pure.md), both sides of a product have a parity constraint. The number of competing cuts is large. A likelihood bound and an overlap count show that paying the logarithm of this number is necessary.
- **M22–M24.** In the [hidden-site proof](../science/isolated.md), an isolated mixed qubit lacks that constraint. Its location is chosen once. Compare a sum of products with a product of sums in the [two-shot enumeration](../verification/README.md).
- **M25–M30.** In the [proof for mixtures](../science/mixed.md), marginal purity bounds work even when different components factor across different cuts. A separate argument with signed axes bounds the nonconstant Pauli terms. Together they recover the same Gaussian separation as the hidden-site calculation.

Harrow supplies the shared moment identity. The remaining steps use the observed mask, the two different null classes and the ordering of the hidden draws. Return to the [theorem](../science/model.md) for the resulting costs and to [related work](../references/RELATED_WORK.md) for the measurement and statistics literature.
