# The cost of one hidden mixed qubit

Consider the [mixed biseparable null](model.md). A single unentangled qubit in the maximally mixed state suffices to attain the power bound. The position of that qubit is hidden. Even when it stays fixed for the entire experiment, the transcript has asymptotically the same testing power as a single Gaussian observation with two possible means.

Fix $`T\lambda^n\to c\in(0,\infty)`$. For every sequence of tests of asymptotic size at most $`\alpha`$, the upper limit of the Haar power is bounded by

```math
\Phi\big((1-\kappa)\sqrt c-z_{1-\alpha}\big).
```

The [test for mixtures](mixed.md) attains this limit.

## Two laws on whole transcripts

The alternative draws one Haar state on all $`n`$ sites. For a prior supported on the null, draw a uniform site $`i`$ and an independent Haar state $`\psi`$ on its complement. Use the same state

```math
(I_i/2)\otimes|\psi\rangle\langle\psi|
```

for all copies. This is a product across the cut isolating $`i`$, so uniform size control implies size control under this prior.

Let $`Q`$ be the one-record law for the completely mixed state. For a subset $`S`$ define

```math
v_S=\frac{Y_S-2^{-|S|}}{1+2^{-|S|}},
\qquad v=v_{[n]},\qquad v_{-i}=v_{[n]\setminus\{i\}}.
```

Under $`Q`$ these variables have mean zero. On a Haar block $`S`$ the mean one-record density is $`1+v_S`$. The [fixed-state reduction](records.md) applies to both laws since $`T=o(2^{n-1})`$. Apply it conditionally on the hidden site and then average. Up to $`o(1)`$ in total variation the alternative and null densities relative to $`Q^{\otimes T}`$ are respectively

```math
L_1=\prod_{\ell=1}^T(1+v^{(\ell)}),
\qquad
L_*=\frac1n\sum_{i=1}^n
\prod_{\ell=1}^T(1+v_{-i}^{(\ell)}).
```

The sum outside the product is essential because the unknown location is common to every record.

## Averaging over locations

For $`0\le\theta\le1`$ define $`L_\theta=\prod_{\ell=1}^T(1+\theta v^{(\ell)})`$. We will show that $`L_*`$ and $`L_\kappa`$ approach each other in mean square under the reference law.

Each site has first two moments $`1/2`$ and $`\lambda`$ under $`Q`$. Independence gives

```math
\mathbb E_Q[Y_S Y_R]
=\lambda^{|S\cap R|}2^{-|S\triangle R|}.
```

Centering subtracts $`2^{-|S|-|R|}`$, negligible compared with $`\lambda^n`$ when both sets omit at most one site. The denominators of the centered variables tend to one. The normalized one-record inner products therefore satisfy, for distinct $`i,j`$,

```math
\frac{\mathbb E_Q v^2}{\lambda^n}\to1,
\qquad
\frac{\mathbb E_Q[v v_{-i}]}{\lambda^n}
\to\frac1{2\lambda}=\kappa,
```

```math
\frac{\mathbb E_Q[v_{-i}v_{-j}]}{\lambda^n}
\to\frac1{4\lambda^2}=\kappa^2,
\qquad
\frac{\mathbb E_Q v_{-i}^2}{\lambda^n}
\to\frac1\lambda .
```

For centered scores $`a,b\ge-1`$, the one-record densities $`1+a`$ and $`1+b`$ have inner product $`1+\mathbb E_Q[ab]`$. Independence raises it to the power $`T`$ for product densities. Thus with $`\mathbb E_0`$ denoting the full reference expectation,

```math
\begin{aligned}
\mathbb E_0 L_*^2
&=\frac1n(1+\mathbb E_Q v_{-1}^2)^T\\
&\quad+\left(1-\frac1n\right)
(1+\mathbb E_Q[v_{-1}v_{-2}])^T\\
&\longrightarrow e^{c\kappa^2}.
\end{aligned}
```

The first term is asymptotic to $`e^{c/\lambda}/n`$. The mixed inner product $`\mathbb E_0[L_*L_\kappa]`$ and the second moment $`\mathbb E_0 L_\kappa^2`$ both converge to $`e^{c\kappa^2}`$. Subtraction proves

```math
\mathbb E_0[(L_*-L_\kappa)^2]\to0 .
```

In particular the change in the probability of **any** transcript event tends to zero. Hiding the site matters. For a revealed site the squared score distance $`\mathbb E_Q[(v-v_{-i})^2]/\lambda^n`$ tends to $`1+1/\lambda-2\kappa=1`$. With a hidden site the effective distance squared is $`(1-\kappa)^2`$.

## The limiting likelihoods

Set $`\Delta=\sum_{\ell=1}^T v^{(\ell)}`$. The [absolute third moment](records.md) gives

```math
T\,\mathbb E_Q |v|^3
=O\left(\left[\frac{r+(1-r)/8}{\lambda}\right]^n\right)
\longrightarrow0 .
```

Here $`r\lt1`$ is necessary for the displayed decay. Also $`T\mathbb E_Q v^2\to c`$. The Lyapunov central limit theorem yields $`\Delta\Rightarrow N(0,c)`$ under the reference law. Since $`|v|\le1`$, the variance of the sum of squares is bounded by $`T\mathbb E_Q|v|^3`$, so that sum tends in probability to $`c`$.

With probability tending to one all $`|v^{(\ell)}|`$ are at most $`1/2`$, by the same third-moment bound. This also handles records where the alternative density vanishes. On this event the cubic Taylor remainder for the summed logarithms tends to zero in probability. Jointly for $`\theta=\kappa,1`$,

```math
\log L_\theta
=\theta\Delta-\tfrac12\theta^2c+o_{\mathbb P_0}(1).
```

The second moments $`\mathbb E_0 L_\theta^2\to e^{c\theta^2}`$ ensure uniform integrability. Under the reference law the pair of densities thus converges in distribution to the Gaussian densities relative to $`G\sim N(0,1)`$,

```math
\ell_\theta(G)=
\exp\big(\theta\sqrt c\,G-\theta^2c/2\big).
```

These densities shift the mean of $`G`$ to $`\kappa\sqrt c`$ under the null and $`\sqrt c`$ under the alternative.

## A bound for every decision rule

Let $`0\le\varphi\le1`$ be the conditional probability of certifying, given the full transcript. The approximations above imply $`\mathbb E_0[\varphi L_\kappa]\le\alpha+o(1)`$ and Haar power $`\mathbb E_0[\varphi L_1]+o(1)`$. For every fixed $`a\gt0`$ that power is at most

```math
a\alpha+\mathbb E_0[(L_1-aL_\kappa)_+]+o(1).
```

Joint convergence and uniform integrability let us replace the expectation in the limit by $`\mathbb E[(\ell_1(G)-a\ell_\kappa(G))_+]`$. The Gaussian likelihood ratio increases with $`G`$. Choose $`a`$ equal to that ratio at $`G=\kappa\sqrt c+z_{1-\alpha}`$. The Gaussian null probability above this threshold is $`\alpha`$, so the two terms involving $`a`$ cancel. The remaining alternative probability is exactly the stated power bound.

Consequently, for fixed size $`\alpha`$ and miss probability $`\beta`$ in $`(0,1/2)`$, the optimal number of attempted pairs is asymptotic to

```math
\left(\frac{z_{1-\alpha}+z_{1-\beta}}{1-\kappa}\right)^2
\lambda^{-n}.
```

Indeed, any fixed fractional increase in this budget gives limiting power strictly above $`1-\beta`$ by the [achieving test](mixed.md). Any fixed fractional decrease gives limiting upper power strictly below it. Smaller budgets are covered by ignoring extra records.
