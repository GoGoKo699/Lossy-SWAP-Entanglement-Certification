# Soundness against mixtures of product states

A biseparable state can mix products across different cuts. A test for a single pure factor can miss every component of such a mixture. We first bound the purity of the whole mixture using its marginals. A weighted Bessel inequality then limits how much the other Pauli terms can add to the global SWAP signal.

Use the [model](model.md) and [record identities](records.md). Let $`T\lambda^n\to c\in(0,\infty)`$. The test below has size at most $`\alpha`$ for all sufficiently large $`n`$ and limiting Haar power

```math
\Phi\big((1-\kappa)\sqrt c-z_{1-\alpha}\big).
```

The [hidden-site bound](isolated.md) gives the converse. The subset scan here uses exponential classical work.

## Screening with a vanishing fraction of the pairs

Write $`A=A_\rho`$ and $`C=C_\rho`$. Choose a fixed $`b`$ satisfying

```math
t\lt b\lt 1/3,
\qquad
D=1+2b+b^2/r\lt\lambda^{-1}.
```

Such a choice exists since $`t\lt 1/3\lt r`$ and $`1+2t+t^2/r\lt 1+3t=\lambda^{-1}`$. One can repeatedly halve the gap from $`1/3`$ to $`t`$ until the strict bound holds.

Use the following single-record statistic for $`A(b)`$, taking the factor on any erased site to be one.

```math
H=\prod_{i=1}^n\left[1+\frac b r M_i(2s_i-1)\right].
```

Averaging over masks replaces $`M_i/r`$ by one. In the two-copy measurement, $`2s_i-1`$ represents twice the local SWAP minus the identity, hence the sum of the three matching nonidentity Pauli pairs. Expansion gives $`\mathbb E_\rho H=A(b)`$. Conditional on the true signs, each factor has second moment either $`D`$ or $`1-6b+9b^2/r`$. The first is larger since $`b\lt r`$. Mask independence gives $`\mathbb E_\rho H^2\le D^n`$.

For every $`S`$ of size $`1\le s\le m`$, also estimate $`C_{\rho_S}(t)`$ by $`Y_S/\lambda^s`$. Its second moment is $`\lambda^{-s}`$. Fix

```math
V=\max\{D,\lambda^{-1/2}\},
\qquad
h=(1+3b)/2,
```

```math
\delta=\tfrac14\min\left\{
\log\frac1{\lambda V},\log\frac1h,\log 2
\right\},
\qquad u=e^{-\delta n}.
```

All three logarithms are positive. Use the same $`2n+1`$ groups of $`\lceil16V^n/u^2\rceil`$ independent pairs for every estimate. Their total cost $`T_0`$ is $`o(\lambda^{-n})`$ because $`\lambda V e^{2\delta}\lt1`$. For each quantity take the median of its group means. By Chebyshev, a group misses the true mean by more than $`u`$ with probability at most $`1/16`$. A majority misses with probability at most

```math
2^{2n+1}(1/16)^{(2n+1)/2}=2^{-2n-1}.
```

There are at most $`2^n`$ estimates including $`A(b)`$. With probability at least $`1-2^{-n}`$ all errors are at most $`u`$, uniformly over fixed states.

Continue only if

```math
\widehat A(b)\le 1+2u,
\qquad
\widehat C_{\rho_S}(t)\le\kappa^s+2u
\quad(1\le s\le m).
```

Failure means no certificate. Except on the simultaneous error event, continuation implies the deterministic bounds

```math
A(b)\le 1+3u,
\qquad
C_{\rho_S}(t)\le\kappa^s+3u.
```

### Haar acceptance

For a Haar pure state each nonidentity Pauli expectation has second moment $`1/(2^n+1)`$. Hence

```math
\mathbb E_{\mathrm{Haar}}[A(b)-1]
=\frac{(1+3b)^n-1}{2^n+1}\le h^n.
```

Markov's inequality and simultaneous accuracy give acceptance of the first screen with probability tending to one. For the marginal screens, the [fixed-state reduction](records.md) allows the product of the Haar mean record laws at a cost $`o(1)`$ in total variation, since $`T=o(2^n)`$. Under this product law the mean for a marginal is

```math
\frac{\mathbb E_Q[Y_S(1+Y_{[n]})]}
     {\lambda^s(1+2^{-n})}
=\frac{\kappa^s+2^{-(n-s)}}{1+2^{-n}}.
```

The extra term is at most $`2^{-m}=o(u)`$. The second moment is unchanged since the squared score depends only on the mask. The same simultaneous accuracy calculation under this law proves that all marginal screens pass with probability tending to one.

## What the screens imply for a biseparable mixture

Suppose both deterministic screening bounds hold. For any nonidentity Pauli string $`P`$ of weight $`w`$, positivity of the terms in $`A(b)-1`$ gives

```math
|\mathrm{Tr}(\rho P)|^2\le 3u b^{-w}.
```

Set $`L=\min\{m,\lfloor\delta n/(2\log(1/b))\rfloor\}`$. On any subset of size $`s\le L`$, Pauli orthogonality gives

```math
\|\rho_S-I/2^s\|_\infty^2
\le 2^{-s}\!\sum_{P\ne I,\ \mathrm{supp}(P)\subseteq S}
 |\mathrm{Tr}(\rho P)|^2
\le 3u b^{-L}.
```

The final inequality uses the full weighted sum in the first screening bound. For $`L\lt s\le m`$ the constant term of $`C_{\rho_S}(t)`$ gives $`\|\rho_S\|_\infty^2\le\mathrm{Tr}(\rho_S^2)\le\kappa^{L+1}+3u`$. Thus all nonempty smaller sides have largest eigenvalue at most

```math
p_n=\max\left\{
\tfrac12+\sqrt{3u b^{-L}},\sqrt{\kappa^{L+1}+3u}
\right\}=\tfrac12+o(1).
```

For each unit product vector $`x\otimes y`$ across such a cut, its projector is bounded above by $`|x\rangle\langle x|\otimes I`$. Consequently

```math
\langle x\otimes y|\rho|x\otimes y\rangle
\le \langle x|\rho_S|x\rangle\le p_n.
```

Average this inequality over a pure-product decomposition of the **same** biseparable $`\rho`$. Each component may use its own smaller side. The left side averages to $`\mathrm{Tr}(\rho^2)`$, so the mixture has purity at most $`p_n`$.

## A weighted Bessel inequality

Write $`C(x)=\sum_w C_w x^w`$. We need a sharper bound than purity alone supplies. For each integer $`1\le K\le n`$, the following bound holds, with convergence for fixed $`K`$ as the register grows.

```math
\sum_{w=0}^K 3^{-w} C_w\le 1+\eta_{n,K},
\qquad \eta_{n,K}\to0 .
```

To see this, choose independent vectors $`v_i`$ uniformly from the six signed coordinate axes in three dimensions. Denote this auxiliary law by $`\nu`$. With $`\sigma=(X,Y,Z)`$ the Pauli matrices, define

```math
F(v)=\sqrt\rho\left[\bigotimes_i(I+v_i\cdot\sigma)\right]\sqrt\rho,
\qquad
g(v)=\mathrm{Tr}F(v).
```

Each factor is positive semidefinite and has mean identity. Thus $`d\mu=g\,d\nu`$ is a probability law. Set $`B=F/g`$ where $`g\gt0`$ and zero elsewhere. Since $`F=0`$ when $`g=0`$, we have $`B\,d\mu=F\,d\nu`$. Positivity and unit trace give $`\mathbb E_\mu\|B\|_{\mathrm{HS}}^2\le1`$.

For each Pauli string $`P`$ of weight $`w\le K`$, let $`p_i`$ label its nonidentity factors and set

```math
f_P(v)=\prod_{i\in\mathrm{supp}(P)}\sqrt3\,v_{i,p_i}.
```

By the second moments of signed axes,

```math
\mathbb E_\mu[f_P B]
=\mathbb E_\nu[f_P F]
=3^{-w/2}\sqrt\rho P\sqrt\rho .
```

Consider the Gram matrix $`G_{PR}=\mathbb E_\mu[f_P f_R]`$. Its diagonal is one. Two unequal axes on a common site make the entry zero. Otherwise, on shared sites the square of the coordinate factor has mean one and kills the linear term by sign symmetry. On sites in exactly one support the linear term selects that Pauli with coefficient $`1/\sqrt3`$. Hence a potentially nonzero off-diagonal entry is $`3^{-j/2}\mathrm{Tr}(\rho P R)`$ with $`1\le j=\mathrm{wt}(P R)\le 2K`$. Using the single-word bound above and taking absolute row sums gives

```math
\|G\|\le1+\eta_{n,K},
\qquad
\eta_{n,K}=\sqrt{3u}\,b^{-K}\sum_{j=0}^K 3^j\binom{n}{j}.
```

For fixed $`K`$, the polynomial factor in $`\eta_{n,K}`$ is dominated by the exponential decay of $`\sqrt u`$. The map $`a\mapsto\sum_P a_P f_P`$ into $`L^2(\mu)`$ has squared norm $`\|G\|`$. Apply its adjoint to each matrix entry of $`B`$ and sum the squared norms. This gives

```math
\sum_{\mathrm{wt}(P)\le K}
 \|\mathbb E_\mu[f_P B]\|_{\mathrm{HS}}^2
\le\|G\|\,\mathbb E_\mu\|B\|_{\mathrm{HS}}^2 .
```

Since $`\|\sqrt\rho P\sqrt\rho\|_{\mathrm{HS}}^2=\mathrm{Tr}(\rho P\rho P)`$, the left side is precisely the weighted sum claimed at the start of this section.

For $`1\le w\le K`$ we have $`(3t)^w\le3t`$. Subtracting the constant term from this weighted inequality therefore gives

```math
\sum_{w=1}^K t^w C_w\le3t(1+\eta_{n,K}-C_0).
```

The higher weights contribute at most $`(t/b)^{K+1} C(b)`$, with $`C(b)\le A(b)`$ by the [record identities](records.md). Adding back $`C_0=\mathrm{Tr}(\rho^2)\le p_n`$ leaves a positive coefficient $`1-3t`$ on the purity. We obtain the explicit bound $`C(t)\le B_n`$ with

```math
B_n=(1-3t)p_n+
\min_{1\le K\le n}\left[
 3t(1+\eta_{n,K})+(t/b)^{K+1}(1+3u)
\right].
```

For each fixed $`K`$, take the upper limit in $`n`$ and then let $`K`$ grow. Since the error terms are nonnegative,

```math
B_n\longrightarrow (1+3t)/2=\kappa.
```

This bound is uniform over the biseparable states satisfying both deterministic screening bounds.

## The decision and its errors

On the remaining $`N=T-T_0`$ independent pairs use

```math
Z=\frac{\sum_{\ell=1}^{N}Y_{[n]}^{(\ell)}}{\sqrt{N\lambda^n}} .
```

After all screens pass, certify genuine multipartite entanglement exactly when

```math
Z\gt \sqrt{N\lambda^n}\,B_n+z_{1-\alpha+1/n}.
```

Return no certificate if $`N\le0`$ or $`1/n\ge\alpha`$. For a fixed state satisfying both deterministic screening bounds, $`C(t)\le A(b)\le1+3u`$. The mean and variance of $`Z`$ are

```math
\sqrt{N\lambda^n}\,C(t),
\qquad 1-\lambda^n C(t)^2 .
```

The variance tends uniformly to one and is at most one. Put $`a_3=r+(1-r)/8\lt\lambda`$. The single-record absolute third moment is $`a_3^n`$, so the centered third absolute moment is at most $`8a_3^n`$. The Berry–Esseen bound for the centered, variance-normalized $`Z`$ is uniformly

```math
O\left(\frac{a_3^n}{\sqrt N\,\lambda^{3n/2}}\right)
=O\big((a_3/\lambda)^n\big).
```

For biseparable states satisfying both deterministic screening bounds the positive critical quantile and variance at most one bound the certification probability by $`\alpha-1/n+o(1/n)`$. For states violating either deterministic screening bound, continuation has probability at most $`2^{-n}`$. Thus the size is at most $`\alpha`$ eventually.

Under the product of the one-record Haar mean laws the normalized mean $`\mathbb E Y_{[n]}/\lambda^n`$ is $`(1+\kappa^n)/(1+2^{-n})\to1`$. The moment calculation gives $`Z\Rightarrow N(\sqrt c,1)`$. The fixed-state reduction transfers this limit to the single Haar draw, and the probability of losing a certificate at the screens tends to zero. Since the threshold converges to $`\kappa\sqrt c+z_{1-\alpha}`$, the claimed power follows.
