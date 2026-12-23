# Why a purity promise changes the cost

Imagine that a pair of detector arrays records one sign at each site. You want to exclude every division of the source into two independent groups. Losing even a single sign hides the parity of a group. Still, an incomplete record can carry evidence about the parity it hid.

## One pair of qubits as an example

Compare two copies of a Bell pair, measuring a SWAP at each of its two sites. The joint state of the copies is symmetric under their full exchange. The two signs must agree. Either marginal is maximally mixed, so each sign has mean one half. The two possible outcomes are therefore $`(+,+)`$ with probability $`3/4`$ and $`(-,-)`$ with probability $`1/4`$. Two copies of a product of two pure qubits always give $`(+,+)`$.

If only one sign survives, seeing a minus still excludes a pure product. A pair of independent maximally mixed qubits, however, also gives a minus with probability $`1/4`$ on that site. Ruling out mixed products calls for information about the joint distribution. This example illustrates the measurement. The [asymptotic theorem](model.md) concerns a random pure target on a large register.

## How much survives erasure?

Under the completely mixed reference, the expected value of a missing sign is $`1/2`$. Multiply the observed signs on a group and insert that expectation for each erasure. For a Haar block this score enters the [exact one-shot likelihood](records.md). Squaring the score removes all dependence on the signs. Each site contributes on average

```math
\lambda=r+(1-r)/4.
```

For $`s`$ sites the second moment is $`\lambda^s`$. A score that used only complete groups and gave zero otherwise would have second moment $`r^s`$. The gap matters for the signal too. For a pure block, the weighted score has mean at least $`\lambda^s`$, while the complete-group score has mean $`r^s`$. At retention $`4/5`$ the two bases are $`0.85`$ and $`0.8`$. The weighted score uses the partial measurements without treating the missing signs as observed outcomes.

## Two ways to hide a product

**Pure source.** If two groups factor, the sign product on each complete group is positive with certainty. Both group scores have a guaranteed mean even after masking. The weakest joint guarantee occurs on equal halves. The [cut scan](pure.md) pays for the number of possible divisions through its logarithm. For the reverse inequality, hide the division and put a random pure state on each half. A bound on typical likelihoods controls the rare pairs of cuts that share almost all their sites.

**Possibly mixed source.** Isolate one completely mixed qubit and put a random pure state on the rest. The small group now looks ordinary. The other group is nearly the whole register. [Averaging over the unknown position](isolated.md) leaves only part of the whole-register signal available for discrimination. This gives a lower bound even for a computer that can process all the records jointly.

**Why that example is sharp.** A large whole-register score can also come from correlations in a biseparable mixture. The [test for mixtures](mixed.md) spends a vanishing fraction of its trials checking those correlations and the marginal scores. Among the states that can pass, the marginal bounds limit the purity of the entire mixture. A weighted Bessel inequality controls the remaining terms. The resulting maximum signal agrees with the hidden-qubit example at leading order.

## What the result leaves open

The exponential rates of the attempted-pair counts are $`\tfrac12\ln(1/\lambda)`$ and $`\ln(1/\lambda)`$. Each trial uses two copies. The classical scan can itself be exponential. The proofs leave open whether the same shot counts admit substantially faster processing. They also leave open the transition when the loss probability decreases with the register size. The [finite checks](../verification/README.md) test the probability identities and supply small examples. The [comparison with earlier work](../references/RELATED_WORK.md) separates loss of classical labels from noise on the quantum state.
