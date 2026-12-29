# What earlier results supply

[Overview](../README.md) · [Theorem](../science/README.md) · [Bibliography](references.bib)

## Monitoring a qubit

[Snizhko, Kumar and Romito](https://arxiv.org/abs/2003.10476) describe a rotating qubit under repeated weak measurements. Their Eqs. (1)–(4) give the measurement operators and click dynamics. Interchanging the bright-state label and setting the click strength to two gives the [projector jump](../science/qubit.md) used here. The no-click evolution and jump reset are established physical ingredients. Independent thinning then gives an ordinary geometric sum of waiting times.

## What timing data can reveal

[Skinner and Dunkel](https://arxiv.org/abs/2105.08681) minimize entropy production subject to waiting-time data for coarse macrostates. Their Eqs. (3)–(4) explain the relationship between distribution and moment constraints. [Pietzonka and Coghi](https://arxiv.org/abs/2305.15392) bound the cost of precision for counting observables, including the variance of the interval between ticks relative to the squared mean. These comparisons motivate charging entropy per click even when no signed current is seen.

The [two-rate construction](../science/threshold.md) can reproduce the qubit's first two gap moments with zero cost at any positive drive frequency in the model. A restriction on the precision of ticks alone therefore cannot give the divergence here. Our test uses the sign of an oscillation in one unlabelled gap law. Alternative models can have correlated gaps and direction-selective marks.

[Seifert's review](https://arxiv.org/abs/2512.07772v1), especially Sections II, III.C–D and V, relates entropy rates, observed ticks and transition-resolved waiting laws. The waiting-time ratio in Eq. (33) uses identifiable events and their reverses. When only the present stationary renewal pattern is observed, comparing its forward and reversed path probabilities gives zero. We instead ask how much entropy every compatible even-state generator must produce.

## Why the frequency alone cannot certify the cost

[Gu](https://arxiv.org/abs/2606.05498), Appendix A, relates stationary currents, traffic and the imaginary part of a generator quadratic form. The eigenmode bound has a factor reflecting how the mode is distributed across states. [Shiraishi](https://arxiv.org/abs/2609.34352) gives a counterexample to inferring dissipation from the second eigenvalue alone. [Dechant](https://arxiv.org/abs/2306.00417) and [Jia](https://arxiv.org/abs/2610.23310) study constraints on power spectra and spectral peaks. A stationary observable's power spectrum depends on correlations, which a single marginal waiting law need not specify.

In [the converse](../science/bound.md) the two test vectors are conditional waiting transforms, each bounded by one in every state. Their product controls the derivative of the observed gap transform. The argument uses the known current estimate without requiring a particular visible eigenvector, its localization factor or a lower bound on stationary weights. Combining the estimate with a bounded timing score gives a cost guarantee stable under total variation error.

## A vanishing fraction of short gaps

A fixed-efficiency estimate can lose all its force when the detector registers only a small fraction of jumps. The [discounted bound](../science/rare-clicks.md#localizing-the-transform-bound) uses the measured mass of short gaps through a real Laplace transform. Its key estimate pairs a fractional power of a forward conditional transform with a reverse weight. Interpolation gives reciprocal weights on the balanced edge flows. This step controls the symmetric part of the generator even if it has enormous traffic. An eigenmode frequency or a waiting-time variance alone supplies no such estimate.

## Constructing an autonomous simulator

Classical waiting times obtained by absorption in finite Markov chains are phase-type laws. [Horváth and Telek](https://arxiv.org/abs/1502.00521) give a constructive proof of O’Cinneide's characterization. Existence of a phase-type realization does not bound its stationary cost after reset. One-way transitions can even give infinite ordinary entropy production.

Two earlier projects clarify the distinction.

- [Quantum Fluorescence Markov Cost](https://github.com/GoGoKo699/Quantum-Fluorescence-Markov-Cost/blob/580e9cdae2f4ce23fe3589897c292e1b95887956/science/exact-state-count.md) obtains an exact hidden-state threshold for fluorescence from a lowering jump. It uses a spectral constraint and a cycle realization. A lowering jump leaves the dark state. The projector here leaves the bright state.
- [Quantum Waiting-Time Aliasing](https://github.com/GoGoKo699/Quantum-Waiting-Time-Aliasing/blob/e27f8b6655532788b17664188a873b00f0d488a9/science/exact-state-count.md) studies a binned record with two click labels, common reset and a biased cycle reproducing a damped mode.

Here the state count is unrestricted. The [bidirectional ring](../science/ring.md) varies the radius of its complex coordinates so that all counted rates stay positive while both silent directions keep comparable rates. The [error threshold](../science/threshold.md) and [parity example](../science/reversal.md) address how costly a classical explanation must be and which notion of reversal that statement requires.

When efficiency falls, the [exact simulator](../science/rare-simulator.md) assigns the oscillatory component to a ring and the remaining density to two slow states. Its cost depends on the time actually spent on the ring per registered click. Bidirectional reset rates are essential, even on a slow edge that carries silent motion in just one direction.
