# Sharp threshold under a purity promise

In the [measurement model](model.md), let $`n=2m`$, fix $`1/3\lt r\lt1`$, and put

```math
\lambda=\frac{1+3r}{4},\qquad \kappa=\frac{1}{2\lambda},
\qquad M=\frac12\binom{2m}{m}.
```

There are $`M`$ unordered balanced cuts. Define the threshold in attempted pairs by

```math
T_*=\lambda^{-m}\ln M
\sim n(\ln 2)\lambda^{-n/2}.
```

**Theorem.** Let $`a_T`$ be the supremum of the certification probability over pure states that factor across at least one nontrivial cut. Let $`b_T`$ be the probability of withholding certification for one Haar pure state drawn once and used throughout, averaged over that draw and the records. For every fixed $`0\lt\varepsilon\lt1`$, as $`m\to\infty`$,

- if $`T\ge(1+\varepsilon)T_*`$, a scan of the cuts gives $`a_T+b_T=o(1)`$,
- if $`T\le(1-\varepsilon)T_*`$, every test, including a randomized test, has $`a_T+b_T\ge1-o(1)`$.

Thus for any fixed error bounds $`0\lt\alpha,\beta\lt1/2`$, the least $`T`$ with $`a_T\le\alpha`$ and $`b_T\le\beta`$ is $`(1+o(1))T_*`$. The scan takes exponential classical work. The lower bound allows arbitrary processing of the records.

The scan uses both sides of each cut. Its guaranteed signal is smallest on balanced cuts. The converse hides one such cut among $`M`$ possibilities and shows why the log likelihood must grow to $`\ln M`$.

## A common reference law

Write $`U_i`$ for the observed sign or $`1/2`$ on erasure, $`Y_S=\prod_{i\in S}U_i`$ and $`s=|S|`$. Under the one-record law $`Q`$ of the maximally mixed state the sites are independent and $`\mathbb E_Q Y_S=2^{-s}`$. The [record identities](records.md) give, for every source,

```math
\mathbb E Y_S^2=\lambda^s,\qquad
\mathbb E |Y_S|^3=\nu^s,\qquad
\nu=r+\frac{1-r}{8}\lt\lambda.
```

It suffices to consider $`T=O(T_*)`$, since the upper bound can discard records beyond $`\lceil(1+\varepsilon)T_*\rceil`$. On this scale

```math
T/2^m=O(m\kappa^m)=o(1),\qquad
T\lambda^n=O(m\lambda^m)=o(1).
```

By the [fixed-state Haar reduction](records.md), the actual Haar record law is within $`o(1)`$ in total variation of the product of its one-record means. The one-record mean has density $`(1+Y_{[n]})/(1+2^{-n})`$ relative to $`Q`$. Its chi-squared divergence from $`Q`$ is

```math
\frac{\lambda^n-4^{-n}}{(1+2^{-n})^2}\le\lambda^n.
```

For the product of the means the divergence is at most $`\exp(T\lambda^n)-1=o(1)`$. Hence the Haar law of the entire transcript is within $`o(1)`$ in total variation of $`Q^{\otimes T}`$. The bound on $`T/2^m`$ also permits the fixed-state reduction separately on two independent Haar halves in the converse.

## The scan above threshold

On a true product cut $`S\mid D`$ both factors are pure. If $`R\subseteq S`$ is the retained part of $`S`$, the rank of its reduced state is at most $`2^{s-|R|}`$ by the Schmidt decomposition within $`S`$. The SWAP identity gives

```math
\mathbb E[Y_S\mid R]
=2^{-(s-|R|)}\mathrm{Tr}(\rho_R^2)
\ge 4^{-(s-|R|)}.
```

Averaging over the mask yields $`\mathbb E Y_S\ge\lambda^s`$, and the same argument applies to $`D`$.

Orient each unordered cut with $`1\le s\le m`$, breaking ties arbitrarily. Write bars for empirical averages over the attempted pairs. Set

```math
Z_S=Y_S+Y_D,\qquad
w_s=\lambda^s+\lambda^{n-s},\qquad
0\lt\delta\lt\frac{\varepsilon}{2(1+\varepsilon)}.
```

Withhold certification if any cut meets its corresponding condition below. Otherwise certify.

```math
\begin{aligned}
s\lt m/2 &\quad\text{and}\quad
\overline Y_S\ge \tfrac{1+\kappa}{2}\lambda^s,\\
s\ge m/2 &\quad\text{and}\quad
\overline Z_S\ge (1-\delta)w_s.
\end{aligned}
```

For a pure product state, take any one true cut. The variances of $`Y_S`$ and $`Z_S`$ are bounded by $`\lambda^s`$ and $`2w_s`$, respectively. Chebyshev's inequality bounds the probability of missing that cut by $`O(1/(T\lambda^m))=o(1)`$, uniformly over states and cuts. This proves the bound on $`a_T`$.

For $`b_T`$ work under $`Q^{\otimes T}`$. On the small sides $`s\lt m/2`$ the mean $`2^{-s}=\kappa^s\lambda^s`$ is at most $`\kappa\lambda^s`$. Since $`|Y_S|\le1`$, Bernstein's inequality gives a crossing probability at most $`\exp(-c_rT\lambda^s)`$ for some $`c_r\gt0`$. Even after summing over $`2^n`$ possible sides this is negligible, since $`T\lambda^{m/2}/n\to\infty`$.

For $`m/2\le s\le m`$, independence of the two sides under $`Q`$ gives the uniform estimates

```math
\begin{aligned}
\mathbb E_Q Z_S &= 2^{-s}+2^{-(n-s)}=o(w_s),\\
\mathbb E_Q Z_S^2 &= w_s+2^{1-n}=(1+o(1))w_s,\\
\mathbb E_Q |Z_S|^3 &\le4(\nu^s+\nu^{n-s})=o(w_s).
\end{aligned}
```

Taylor expansion on $`[-2,2]`$ gives $`\ln\mathbb E_Q e^{Z_S}\le(1/2+o(1))w_s`$. Applying Markov's inequality to $`\exp(T\overline Z_S)`$ and summing over cuts bounds the probability of any such crossing by

```math
2^n\exp\!\left[-(1/2-\delta-o(1))T\,2\lambda^m\right],
```

using $`w_s\ge2\lambda^m`$. This tends to zero since $`\ln M\sim n\ln2`$ and $`(1-2\delta)(1+\varepsilon)\gt1`$. The total variation bound transfers this conclusion to the fixed Haar source.

## A hidden balanced cut below threshold

Choose one of the $`M`$ cuts uniformly and independently draw one Haar pure state on each half. Keep the cut and both factors fixed for all $`T`$ records. This prior is supported on the pure biseparable null. The fixed-state reduction on each half incurs total variation $`o(1)`$ uniformly in the cut. Conditional on the cut, the resulting product law has one-record likelihood relative to $`Q`$

```math
L_S=f_S f_D,\qquad
f_S=\frac{1+Y_S}{1+2^{-m}},\qquad
f_D=\frac{1+Y_D}{1+2^{-m}}.
```

The mixture averages products of these likelihoods over the cut. We show it approaches $`Q^{\otimes T}`$ in total variation.

### Truncation costs vanishing mass

Put $`h=\lambda^m`$ and $`u=2^{-m}`$. Under $`Q`$, $`f_S`$ has mean one and

```math
\begin{aligned}
\mathbb E_Q(f_S-1)^2&=\frac{h-u^2}{(1+u)^2}\sim h,\\
\mathbb E_Q|f_S-1|^3&=O(\nu^m+u^3)=o(h).
\end{aligned}
```

On $`[0,2]`$, with continuous extensions at zero,

```math
\begin{aligned}
x\ln x&=(x-1)+\tfrac12(x-1)^2+O(|x-1|^3),\\
x(\ln x)^2&=O((x-1)^2).
\end{aligned}
```

The two factors are independent under both $`Q`$ and $`L_S\,dQ`$. Under the latter law, $`\ln L_S`$ thus has mean $`(1+o(1))h`$ and variance $`O(h)`$. Zero likelihood outcomes have zero mass there.

Let $`W_S`$ be the product of $`L_S`$ over the $`T`$ records. Define

```math
B=M^{1-\varepsilon/2},\qquad
\widetilde W_S=W_S\,\mathbf 1_{\{W_S\le B\}}.
```

Under the law with density $`W_S`$ the mean of $`\ln W_S`$ is at most $`(1-\varepsilon+o(1))\ln M`$ and its variance is $`O(\ln M)`$. Chebyshev's inequality gives, uniformly in the cut,

```math
\mathbb E_{Q^{\otimes T}}(W_S-\widetilde W_S)
=O(1/\ln M)=o(1).
```

### Most pairs of cuts have negligible correlation

For balanced cuts $`S\mid D`$ and $`S'\mid D'`$, write $`k=|S\setminus S'|`$. Changing the orientation of either cut interchanges $`k`$ and $`m-k`$. By site independence,

```math
\mathbb E_Q Y_S Y_{S'}=\lambda^{m-k}4^{-k}
=h(4\lambda)^{-k}.
```

Set $`q=(4\lambda)^{-1}\lt1`$. Expanding the four factors gives

```math
\begin{aligned}
(1+u)^4\mathbb E_Q L_S L_{S'}
={}&1+4u+2u^2+2h(q^k+q^{m-k})\\
&+4hu+h^2.
\end{aligned}
```

Indeed each triple contains one complementary pair and contributes $`hu`$. The fourfold product contributes $`h^2`$.

Fix $`0\lt\eta\lt1/2`$. If $`\min(k,m-k)\ge\eta m`$, independence over records gives

```math
\mathbb E_{Q^{\otimes T}} W_S W_{S'}
\le\exp\!\left[T(4h q^{\eta m}+4hu+h^2)\right]
=1+o(1),
```

uniformly because $`Th=O(m)`$. Truncation can only reduce this bound.

For all other pairs, including identical cuts, the truncated cross moment is at most $`B`$, since $`\widetilde W_S\le B`$ and $`\mathbb E_{Q^{\otimes T}}\widetilde W_{S'}\le1`$. To count these pairs, orient the second cut uniformly. The fraction is at most

```math
\frac{2\sum_{j\le\eta m}\binom{m}{j}^2}{\binom{2m}{m}}
\le \exp\!\left[(2H(\eta)-2\ln2+o(1))m\right],
```

where $`H(x)=-x\ln x-(1-x)\ln(1-x)`$. Choose $`\eta`$ so small that $`2H(\eta)\lt\varepsilon\ln2`$. The fraction times $`B`$ tends to zero.

### From the mixture to worst-case error

Under $`Q^{\otimes T}`$, the average of the $`\widetilde W_S`$ over unordered balanced cuts has mean $`1-o(1)`$ and second moment at most $`1+o(1)`$. It converges to one in mean square. Restoring the discarded mass costs $`o(1)`$ in mean absolute deviation, so the untruncated mixture is within $`o(1)`$ in total variation of $`Q^{\otimes T}`$.

Undoing both fixed-state reductions, the actual product prior and the actual Haar alternative induce transcript laws at total variation distance $`o(1)`$. For any test, its certification probability averaged over the product prior is therefore at least $`1-b_T-o(1)`$. The supremum $`a_T`$ dominates this average, proving the converse.
