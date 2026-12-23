# From a single SWAP sign to the price of a purity promise

The first 12 milestones connect the device, the random-state model and the error criterion. The remaining 18 cover the shared reduction and the two different pairs of matching bounds. More space goes to the second phase because hiding a balanced cut and hiding a single qubit require distinct statistical arguments. The [bridge](BRIDGE.md) develops the common starting point.

## Background and preliminaries

### M01 · What counts as a shot?

Two copies of the same register reach the detector. Every attempt costs a pair, even if its record is empty.

Start with the resource that both tests share. [Experiment and theorem](../science/model.md)

### M02 · What does a local SWAP reveal?

Exchanging two qubits separates their singlet from their three-dimensional symmetric sector. The reported sign forgets distinctions inside the latter.

M01 gives the inputs to the local comparison. [Experiment and theorem](../science/model.md)

### M03 · Why multiply signs?

Partial swaps commute and their product exchanges an entire subsystem. Its expectation gives the purity of that subsystem.

M02 turns local outcomes into a joint observable. [Record identities](../science/records.md)

### M04 · Which divisions must a certificate exclude?

A pure product across a cut has two pure factors. A mixture can use a different cut in every term and have no pure marginal.

M03 explains why the two classes demand different evidence. [Experiment and theorem](../science/model.md)

### M05 · What is a missing sign worth?

The completely mixed reference has three positive dimensions per negative one. An unobserved sign under this reference has mean one half.

M02–M03 give a reference value for an erased site. [Record identities](../science/records.md)

### M06 · Why are the signs dependent?

A pure double copy is symmetric under exchanging the entire register. Its local outcomes must have positive product even when individual signs fluctuate.

M03 and M05 meet in the Bell-pair example. [Bell example](../science/README.md)

### M07 · How can purity enter a weighted score?

Distinguish the squared Pauli expectations in $`A`$ from the overlaps with Pauli conjugates in $`C`$. Their constant terms already differ for a mixed state.

M03–M05 connect measurement averages to operator expansions. [Record identities](../science/records.md)

### M08 · What does a Haar moment average?

A single random direction supplies the same projector on every tensor factor. Averaging projects onto the symmetric subspace with a trace normalization.

M06 extends from two copies to any moment order. See also Harrow, Proposition 6. [Record identities](../science/records.md)

### M09 · Why use four copies to study a two-copy device?

Squaring a sign-pattern probability uses two pairs from the same random state. Its average therefore depends on a fourth moment.

M08 distinguishes variability across states from shot noise. [Record identities](../science/records.md)

### M10 · When are two experiments statistically close?

Total variation bounds every change in test probability. Relative entropy adds across independent trials and is bounded by chi-squared divergence.

M09 supplies the discrepancy to control over many trials. [Record identities](../science/records.md)

### M11 · What are the two error guarantees?

Size protects every allowed biseparable state. Power averages over a Haar draw made once. A prior on the null can bound what any test achieves.

M04 and M10 turn physical alternatives into a decision problem. [Experiment and theorem](../science/model.md)

### M12 · What does an optimal shot count require?

An achievable decision and a converse for all processing must meet at the same cost. Keep the apparatus, two errors and one-draw promise fixed when comparing them.

M01–M11 assemble the common experiment and its two null classes. [Experiment and theorem](../science/model.md)

## Narrative and innovation

### M13 · How does an incomplete record enter the likelihood?

Average the complete parity constraint over unseen signs under the reference. A half for every erasure appears inside the exact Haar mean likelihood.

M05–M08 yield a score for each block, including partially observed ones. [Record identities](../science/records.md)

### M14 · Which moment sets the exponential scale?

Only the mask affects the squared score. Each site contributes $`\lambda`$, and the absolute third moment has a strictly smaller base at fixed loss.

M13 gives the scale of noise and the size of approximation errors. [Record identities](../science/records.md)

### M15 · Why is the Haar mean safe to use here?

Group the 24 permutations into three classes. Summing the resulting relative variances with their probability weights controls a whole transcript even when rare strings fluctuate strongly.

M08–M10 and M13 justify the reduction below the block dimension. Check it in the [exact sums](../verification/README.md). [Record identities](../science/records.md)

### M16 · What evidence survives on a true pure cut?

The missing qubits bound the rank on the retained sites of either pure factor. Their purity therefore guarantees a minimum signal on both sides.

M03 and M14 convert a rank constraint into a uniform guarantee. [Pure cut proof](../science/pure.md)

### M17 · Why use both sides near balance?

Small factors separate easily. Near equal sizes the sum of the two signals supplies the constant needed to scan exponentially many possible cuts.

M15–M16 allow the Haar error to be bounded under the independent reference. [Pure cut proof](../science/pure.md)

### M18 · What can conceal the division?

Fix one unordered balanced cut and two independent Haar factors for every trial. The reference approximates the full target, while the null averages products of cut likelihoods.

M11 and M15 construct a hard prior at the scale of the scan. [Pure cut proof](../science/pure.md)

### M19 · Why cap the likelihood?

The log likelihood under its own cut law concentrates below the log number of cuts at subcritical budgets. Clipping the rare excess keeps almost all the mass.

M14 and M18 control the effect of atypically informative records. [Pure cut proof](../science/pure.md)

### M20 · How do pairs of cuts interact?

Distant cuts have almost independent likelihoods. Nearly coincident cuts are rare enough for the clipped bound to control their total contribution.

M19 turns the overlap count into a second-moment estimate. [Pure cut proof](../science/pure.md)

### M21 · Where does the pure threshold come from?

The hidden-cut mixture and the Haar target approach each other below the scan threshold. The logarithm of the number of divisions multiplies the inverse half-register moment.

M17 and M20 match construction to impossibility for the first class. [Pure cut proof](../science/pure.md)

### M22 · How can a single qubit hide a product?

A maximally mixed site carries the reference law. Its complement is an almost full Haar block. Choosing the site once places the location average outside the product over shots.

M04 and M18 change the prior precisely where mixtures become admissible. [Hidden-site converse](../science/isolated.md)

### M23 · What is lost when the site is hidden?

Separate equal-site and distinct-site inner products. The first contribution vanishes after averaging and the second leaves a whole-register score scaled by $`\kappa`$.

M14 and M22 explain the [finite comparison](../verification/README.md) with a revealed site. [Hidden-site converse](../science/isolated.md)

### M24 · Why do normal quantiles determine power?

The small third moment controls the logarithm expansion and the central limit. The two shifted Gaussian laws then bound every decision through their likelihood ratio.

M10 and M23 give a converse with an explicit leading constant. [Hidden-site converse](../science/isolated.md)

### M25 · What could mimic the whole-register signal?

The global score contains positive Pauli overlaps beyond the purity. Even a biseparable example can have a normalized score above one.

M07 and M24 show what a matching test must control. See the [mixed Bell example](../verification/README.md). [Test for mixtures](../science/mixed.md)

### M26 · Can all the required marginals be checked affordably?

Group means with a median give simultaneous control. Their second-moment bases and strict slack at fixed retention make the fraction of pairs used vanish.

M14–M15 and M25 separate the preliminary estimates from the final test. [Test for mixtures](../science/mixed.md)

### M27 · How can different cuts bound one purity?

Bound the largest eigenvalue on every smaller side. Average the product-vector bound against the very mixture being tested to bound its purity by one half plus a vanishing error.

M04 and M26 turn many marginal tests into one global constraint. [Test for mixtures](../science/mixed.md)

### M28 · How are the remaining overlaps limited?

Signed coordinate axes turn low-weight Pauli words into nearly orthogonal functions. Apply Bessel’s bound and suppress the tail, taking the size limit before increasing the degree.

M07 and M26–M27 give the sharp upper bound $`\kappa+o(1)`$ on the normalized signal for passing nulls. [Test for mixtures](../science/mixed.md)

### M29 · How does the decision attain the converse?

Use fresh pairs and a conservative threshold. Uniform normal approximation protects the null while the Haar target reaches the required power.

M24 and M28 identify the same Gaussian separation by independent arguments. [Test for mixtures](../science/mixed.md)

### M30 · What is the value of knowing that the source is pure?

The hardest scale moves from half a register to the full register. The shot exponent doubles at fixed retention and fixed errors. This leaves classical efficiency, varying loss and other measurement models unresolved.

M12, M21 and M29 give the two optimal costs and their shared limits. Compare [prior work](../references/RELATED_WORK.md). [Experiment and theorem](../science/model.md)
