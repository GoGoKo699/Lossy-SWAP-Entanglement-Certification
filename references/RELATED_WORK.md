# Related work and proof dependencies

The [measurement model](../science/model.md) fixes the apparatus and varies
the class of states protected against false certification. Each trial yields
a mask and local SWAP signs. A single Haar draw supplies the target throughout.
The [bibliography](references.bib) gives the versions cited below.

## Haar moments and the observed law

The moment identity comes from Aram W. Harrow,
[*The Church of the Symmetric Subspace*](https://arxiv.org/pdf/1308.6595v1#page=5),
arXiv:1308.6595v1, §1, Proposition 6, equation (7), pp. 5–6.
It expresses the Haar moment as a sum of permutation operators.
The [record calculation](../science/records.md) uses order two for the
mean law and order four for the mean chi-squared divergence. The latter
controls the error from replacing repeated uses of one source by a product
of mean laws. It allows large relative errors on individual rare outcomes.

[Bouland, Giurgică-Tiron and Wright](https://arxiv.org/abs/2410.12706v1),
Theorem 2 and §5, equations (44)–(47), give the ideal hidden-cut algorithm
and the full-sign Haar law. With Haar factors they recover the cut using
linearly many copies. [Hinsche, Eisert and Carrasco](https://arxiv.org/abs/2505.15770v3),
Theorem 8, treat multiple hidden factors.
[Simidzija et al.](https://arxiv.org/abs/2603.15733v1) study weak entanglement
between registers. Here each pure biseparable state factors exactly.
Independent erasures hide some of the signs needed to test their parities.

## Product tests and genuine multipartite entanglement

[Jones and Montanaro](https://arxiv.org/abs/2406.16827v1), Theorem 2,
give an $`\Omega(n/\log n)`$ copy lower bound for testing whether a pure
state factors across some cut under a distance promise.
[Beckey et al.](https://arxiv.org/abs/2510.07820v2), Theorem 4.4,
prove an exponential lower bound for adaptive single-copy measurements.
[Akresh and Beckey](https://arxiv.org/abs/2608.27217v1) analyze two-party
product testing under positive partial transpose constraints.
[Li et al.](https://arxiv.org/abs/2504.21076v3) construct witnesses using
restricted measurements including stabilizers of target graph states.

The [pure-state lower bound](../science/pure.md) compares a Haar state on
the entire register with two independent Haar states on complementary blocks.
Its key estimate controls overlaps of masked likelihoods for different
balanced cuts. For a [biseparable mixture](../science/mixed.md), the
components can use different cuts. A single hidden maximally mixed site
then gives the [sharp power bound](../science/isolated.md).

## Weight enumerators and statistics

The polynomials $`A`$ and $`C`$ use the two
[Shor–Laflamme](https://doi.org/10.1103/PhysRevLett.78.1600) enumerators
called $`A`$ and $`B`$ by [Rains](https://arxiv.org/abs/quant-ph/9612015v1),
§1, with both arguments equal to the density operator.
[Shi et al.](https://arxiv.org/abs/2406.18280v2), Theorem 8,
identify shadow enumerators with parallel SWAP probabilities.
[Miller et al.](https://arxiv.org/abs/2408.16914v2), Theorems 7–8,
give robustness and sampling guarantees for Bell measurements.
The mixed-state argument derives the moments under flagged erasure and
bounds the low weights using a signed-axis Gram matrix after screening.

The power calculation uses the independent, identically distributed
[Berry–Esseen inequality](https://arxiv.org/abs/1111.6554v1) within each
system size. The converse applies the
[Neyman–Pearson principle](https://doi.org/10.1098/rsta.1933.0009) to
the two limiting Gaussian shifts.

## Comparison with noisy purity testing

[Cotler, Gong and Kannan](https://arxiv.org/abs/2512.10929v2), Theorem 2.4
and Appendix E.1, study pure versus maximally mixed states with physical
noise on copies. Two related calculations make the numerical overlap precise.

- [Collective Purity Advantage][pair] derives a weighted Bell statistic for
  repeated pairs after depolarization.
- [Quantum Purity Noise Budget][unital], Theorem T3, gives the collision
  factor for independent unital channels with a collective receiver.

For identical depolarizing channels, setting $`\eta^4=r`$ makes their
one-site collision factor equal to $`\lambda=(1+3r)/4`$. The receiver
here sees only classical signs and masks. Its false-positive guarantee
covers all states in the specified biseparable class.

[pair]: https://github.com/GoGoKo699/Collective-Purity-Advantage/blob/05730a0509b3f83e544b2709fa9fe685339e011d/science/pair_comparison.md
[unital]: https://github.com/GoGoKo699/Quantum-Purity-Noise-Budget/blob/26f8a84960aa8a4321b83c599842571273b70935/science/unital_collective.md
