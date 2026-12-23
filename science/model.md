# What it costs to rule out a product cut

A certificate of genuine multipartite entanglement (GME) rules out every way to split the system into two unentangled parts, including mixtures whose split varies. Knowing that the source is pure removes those mixtures from consideration. We quantify the value of this information with the apparatus held fixed.

## One experiment

Let $`n=2m`$ qubits have one unknown density matrix $`\rho`$. Each of $`T`$ trials consumes two fresh independent copies. At site $`i`$, measure the SWAP $`F_i`$ of the corresponding qubits, with outcomes $`s_i=\pm1`$ and projectors $`(I+s_i F_i)/2`$. A Bell measurement that reports only singlet versus triplet implements this test. It can use one CNOT and one Hadamard per pair followed by computational measurement. The negative sign corresponds to the singlet. No other Bell labels are available.

An independent mask bit $`M_i`$ is one with known probability $`r`$. The observer receives every mask bit and just the signs with $`M_i=1`$. Masks are independent of the system, the signs and each other, also across trials. Signs within a trial can be strongly correlated. The data contain no state description, quantum output or second measurement setting. All classical decision rules, including randomized ones, are allowed.

A pure biseparable state factors across some nontrivial cut $`S\mid S^c`$. Each factor can be internally entangled. Let $`\mathcal P`$ be the set of these pure density matrices and $`\mathcal B`$ their convex hull. For a mixed input the copies have state $`\rho^{\otimes 2T}`$. They do not share a hidden draw of one component of a decomposition.

A test outputs a certificate or declines. With null class $`\mathcal N`$ its size and miss probability are

```math
\begin{aligned}
\alpha_T&=\sup_{\rho\in\mathcal N}
 \Pr_\rho(\text{certify}),\\
\beta_T&=\mathbb E_{\psi\sim\mathrm{Haar}}
 \Pr_\psi(\text{decline}).
\end{aligned}
```

The Haar draw is a unit vector on the full register, sampled **once** and reused. The target has GME almost surely since each product cut is a lower-dimensional set and there are finitely many cuts. A decline is inconclusive. No uniform power guarantee is made for all entangled states.

## Sharp shot counts

Write $`T_{\mathcal N}(\alpha,\beta)`$ for the least fixed number of trials achieving size at most $`\alpha`$ and miss probability at most $`\beta`$. Use natural logarithms, standard normal distribution function $`\Phi`$ and quantiles $`z_u=\Phi^{-1}(u)`$. Define

```math
\lambda=\frac{1+3r}{4},\qquad
\kappa=\frac{1}{2\lambda},\qquad
t=\frac{1-r}{1+3r}.
```

**Theorem.** Fix $`1/3\lt r\lt1`$ and $`0\lt\alpha,\beta\lt1/2`$. As $`n=2m`$ tends to infinity,

```math
T_{\mathcal P}(\alpha,\beta)
\sim \lambda^{-m}\ln\!\left(\frac{\binom{2m}{m}}2\right)
\sim n\ln(2)\,\lambda^{-n/2},
```

```math
T_{\mathcal B}(\alpha,\beta)
\sim \lambda^{-n}
\left(\frac{z_{1-\alpha}+z_{1-\beta}}{1-\kappa}\right)^2.
```

For the pure null, the [cutoff proof](pure.md) gives vanishing errors above any fixed relative margin and rules out even a fixed advantage below it. For the mixed null, at $`T\lambda^n\to c\in(0,\infty)`$ the best limiting power at size $`\alpha`$ is

```math
\Phi\!\left((1-\kappa)\sqrt c-z_{1-\alpha}\right).
```

The [test](mixed.md) and [adversarial ensemble](isolated.md) give the two directions. The sample count follows by taking $`c`$ just above or below the value giving power $`1-\beta`$. Extra records can always be ignored.

## Resource and scope checks

- Count $`2T`$ copies, $`nT`$ pair measurements and $`O(nT)`$ ternary records. With pairs adjacent, measurement depth per trial is constant. Copy production and routing to the paired layout are external inputs.
- A direct implementation enumerates at most $`2^n`$ subsets and spends $`O(n2^nT)`$ arithmetic operations. It can store the records and scan one subset at a time. This is a statistical optimum with an exponential classical implementation.
- At $`r=1`$ the third-moment estimate underlying the Gaussian limit no longer decays. At $`r=1/3`$ the parameter $`\kappa`$ reaches one. Neither endpoint nor a joint limit with changing retention follows from the theorem.
- A different quantum measurement, access to more local labels, source drift or state-dependent erasures changes the problem.

Continue with [how a partial record carries purity information](records.md).
