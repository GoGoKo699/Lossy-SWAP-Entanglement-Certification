# From missing signs to a law for repeated trials

This page derives the shared input to both [testing theorems](model.md). The first step is exact for every density matrix. The last step justifies an approximation only at the trial counts used in the proofs.

## What one record tells us

Use the observed SWAP sign $`s_i`$ when available and put $`U_i=1/2`$ otherwise. For a subset $`S`$ of $`s`$ sites write $`Y_S=\prod_{i\in S}U_i`$, including $`Y_\varnothing=1`$. Let $`R`$ denote the retained sites within $`S`$. The product of the SWAPs on $`R`$ exchanges the two copies of that subsystem. Tracing out the other sites gives

```math
\mathbb E_\rho[Y_S\mid R]
=2^{-(s-|R|)}\mathrm{Tr}(\rho_R^2).
```

Indeed, in any basis the trace of a swap against $`A\otimes B`$ is $`\sum_{ij} A_{ij}B_{ji}=\mathrm{Tr}(AB)`$. In particular a site with no information beyond the maximally mixed reference has mean sign $`1/2`$. Assigning this value to an erasure will also follow from the exact likelihood below.

Only the mask affects absolute values. Thus for every source

```math
\mathbb E Y_S^2=\lambda^s,\qquad
\mathbb E|Y_S|^3=\nu^s,\qquad
\nu=r+(1-r)/8\lt\lambda .
```

For the maximally mixed reference law $`Q`$, the singlet and triplet probabilities are $`1/4`$ and $`3/4`$ by dimension, independently across sites. Then $`\mathbb E_Q U_i=1/2`$ even after masking.

## Why the score differs from purity

Use unphased Hermitian Pauli words on a block with state $`\omega`$. Let $`w(P)`$ count nonidentity sites. Define two polynomials

```math
\begin{aligned}
 A_\omega(x)&=\sum_P x^{w(P)}(\mathrm{Tr}\,\omega P)^2,\\
 C_\omega(x)&=\sum_P x^{w(P)}\mathrm{Tr}(\omega P\omega P).
\end{aligned}
```

Both have nonnegative coefficients. For the second polynomial this follows from the squared Hilbert–Schmidt norm of $`\sqrt\omega P\sqrt\omega`$. Their constant terms are respectively one and the purity. We use the [weight enumerator formalism](../references/RELATED_WORK.md) in this normalization.

Let $`D_i=X\otimes X+Y\otimes Y+Z\otimes Z=2F_i-I`$ act on the two qubits at site $`i`$. With $`K_x=\prod_{i\in S}(I+x D_i)`$ and $`F_S=\prod_{i\in S}F_i`$, the two polynomials are the expectations of $`K_x`$ and $`F_S K_x`$ on two copies. To see the second identity, expand the product and trace each matching Pauli pair against the swap. For $`0\le x\le1/3`$, each factor has eigenvalues $`1+x`$ and $`1-3x`$. Hence $`K_x`$ is positive semidefinite and commutes with $`F_S`$. The operator $`(I-F_S)K_x`$ is positive semidefinite, proving $`C_\omega(x)\le A_\omega(x)`$.

For $`t=(1-r)/(1+3r)`$ the mask-averaged local score operator satisfies

```math
rF_i+\tfrac{1-r}{2}I
=\tfrac12(I+r D_i)
=\lambda F_i(I+tD_i).
```

Multiply across sites and take the expectation to obtain

```math
\mathbb E_\rho Y_S
=2^{-s} A_{\rho_S}(r)
=\lambda^s C_{\rho_S}(t).
```

The scaled mean contains the purity and additional nonnegative terms. This is exactly why the [mixed-state test](mixed.md) must control correlations before interpreting a large global score.

## The mean law of a Haar block

Take a block of $`k\ge1`$ qubits with $`d=2^k`$. Denote its full-sign law for a pure draw by $`P_\psi`$ and its mean by $`\overline P`$. For a sign string $`y`$ let $`\Pi_y`$ be the tensor product of the local sign projectors. Its rank $`R_y`$ is three raised to the number of plus signs. Every pure double copy has global SWAP eigenvalue one. Odd numbers of negative signs are impossible.

We use the [symmetric-subspace identity](https://arxiv.org/abs/1308.6595) of Harrow, Proposition 6. For $`\psi`$ denoting the rank-one projector and $`W_\pi`$ permuting the copies,

```math
\mathbb E_\psi\psi^{\otimes j}
=\frac{\sum_{\pi\in S_j} W_\pi}
 {d(d+1)\cdots(d+j-1)} .
```

With $`j=2`$ it gives $`\overline P(y)=2R_y/[d(d+1)]`$ for even strings. The full-sign probability under the maximally mixed reference is $`R_y/d^2`$. The likelihood ratio is therefore $`(1+\prod_i y_i)/(1+2^{-k})`$. Passing through an independent mask averages this ratio over missing signs under the reference. Each missing sign averages to one half. On a block $`S`$ the **observed** one-record density relative to the reference becomes

```math
\frac{1+Y_S}{1+2^{-k}}.
```

This density describes an ensemble mean. A fixed pure state can have a different distribution.

## How long can we use that law?

The true transcript uses the same state in every trial. We first control how far its conditional one-record law lies from the mean. For an even string abbreviate $`R=R_y`$. The fourth Haar moment gives

```math
\mathbb E_\psi P_\psi(y)^2
=\frac{4R^2+4R+16R^2/d}
 {d(d+1)(d+2)(d+3)} .
```

Here is the contraction explicitly. In the trace with $`\Pi_y\otimes\Pi_y`$, swapping within either pair on the left or right has no effect because the total sign is positive. Of the 24 permutations, four preserve the pairs individually, giving trace $`R^2`$ each. Four exchange the two pairs, giving $`\mathrm{Tr}(\Pi_y^2)=R`$. Each remaining permutation sends one member of each original pair to each output pair. Within-pair permutations reduce all 16 to the middle transposition. Its trace is $`\mathrm{Tr}[(\mathrm{Tr}_2\Pi_y)^2]=R^2/d`$ because each local projector has scalar partial trace, hence $`\mathrm{Tr}_2\Pi_y=(R/d)I`$.

There are $`d/2`$ even strings, with ranks summing to $`d(d+1)/2`$. Divide the second moments by the corresponding means and sum over their common support. With chi-squared divergence defined by this sum minus one,

```math
\begin{aligned}
\mathbb E_\psi\chi^2(P_\psi\Vert\overline P)
&=\sum_{y\ \mathrm{even}}
\frac{2(R_y+1+4R_y/d)}{(d+2)(d+3)}-1\\
&=\frac{d-2}{(d+2)(d+3)} .
\end{aligned}
```

This integrated estimate tolerates large relative errors on rare strings. For example, when $`k`$ is even, the all-minus pattern has rank one and relative variance $`(d-1)/(d+3)`$.

Write $`P_\psi^r`$ and $`\overline P^r`$ for the masked laws. Conditioning the likelihood ratio contracts its squared deviation from one. By convexity of total variation, Pinsker's inequality, additivity of relative entropy on products and $`D(P\Vert Q)\le\chi^2(P\Vert Q)`$, respectively,

```math
\begin{aligned}
&\mathrm{TV}\!\left(\mathbb E_\psi[(P_\psi^r)^{\otimes T}],
  (\overline P^r)^{\otimes T}\right)\\
&\quad\le\mathbb E_\psi
 \sqrt{T D(P_\psi^r\Vert\overline P^r)/2}\\
&\quad\le\sqrt{\frac{T(d-2)}{2(d+2)(d+3)}} .
\end{aligned}
```

The bound also controls the expected conditional total variation. It vanishes for $`T=o(2^k)`$. For independent blocks add the separate bounds by the triangle inequality, conditional on their positions. Only after forming the full transcript may one average the hidden cut or location. This order is essential in both the [balanced-cut](pure.md) and [isolated-site](isolated.md) lower bounds.
