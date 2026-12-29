# Thirty milestones from click times to hidden entropy

[Reading guide](README.md) · [Main theorem](../science/README.md#main-theorem) · [Finite checks](../verification/README.md)

The first eleven milestones bring two descriptions of the same observation together. One starts from hidden classical transitions and the other from a monitored qubit. The remaining nineteen develop the lower bound, construct competing models and locate the assumptions that decide the answer. Section and equation numbers for Seifert refer to the [2025 review, version 1](https://arxiv.org/pdf/2512.07772v1).

## Background and preliminaries

### M01 · What produces a stationary flow?

Distinguish how often a system occupies a state from how often it traverses an edge. Multiplying the occupation probability by the transition rate gives the directed flow. This is the starting point for comparing histories.

Read Seifert §II, Eq. (1), and the [classical generator](../science/README.md#experiment-and-comparison).

### M02 · When do opposite flows balance?

Use M01 to pair each directed flow with its reverse. Explain why detailed balance makes each pair's entropy contribution vanish and why a strictly one-way pair is costly even when its rate is tiny. This fixes the quantity being charged.

Read Seifert §II, Eqs. (1) and (6), and [cost and error](../science/README.md#cost-and-error).

### M03 · Which events cause a click?

Starting with M01, allow a transition to be counted in just one direction. A clock can also click while the state stays put. Separate the generator of state motion from the counted rates before applying M02 to the underlying chain.

Read [the counting rules](../science/README.md#experiment-and-comparison) and the [clockwise counting example](../science/bound.md#current-and-traffic).

### M04 · Where does the stopwatch start?

Compare an interval selected at a click with the interval containing a randomly chosen time. Use the marked flows of M03 to weight the state immediately after a typical click. This choice determines the initial distribution for predicting the next gap.

Read Seifert §V, Eqs. (27)–(28), and [the Palm gap](../science/qubit.md).

### M05 · What information does silence carry?

From M03 and M04, remove the counted channels while retaining their probability loss. Evolving the remaining mass and multiplying by the exit rates gives one gap density even when the hidden state remembers earlier clicks. Explain why losing the transition labels matters.

Read Seifert §V, Eqs. (29)–(33), and the [no-click generator](../science/README.md#experiment-and-comparison).

### M06 · Why does a qubit click in fringes?

Return to M04 with a physical reset. A projector jump leaves the qubit bright, and the drive moves amplitude away and back. Follow the unnormalized bright amplitude to see how its squared magnitude determines the next-click density and its isolated zeros.

Read [projector monitoring](../science/qubit.md#projector-monitoring).

### M07 · What survives a missed jump?

Apply M06 to a detector that reports each jump independently. Every missed jump still restarts the qubit. Explain why the registered gap is a geometric sum of independent ideal gaps, and how the sum changes its Laplace transform and mean.

Read [missed detections](../science/qubit.md#missed-detections).

### M08 · Can a reversed click film reveal the drive?

Use M04 and M07 to place an ordinary time uniformly inside a length-biased gap. Independent gaps on either side exchange roles under reflection. Contrast that visible symmetry with the hidden flow test of M02.

Read Seifert §II, Eq. (6), and [stationary renewal symmetry](../science/qubit.md#missed-detections).

### M09 · How much can two moments tell us?

Use M07 to compute the relative variance and compare it with an exponential gap. Then use M02 to explain how a reversible mixture can match both moments. A long-time count variance and a single-gap variance need separate treatment when gaps are correlated.

Read Seifert §III.C, Eq. (16), and the [two-mean example](../science/qubit.md#missed-detections).

### M10 · What does a gap error guarantee?

Use M05 to compare two normalized densities. Explain why total variation limits the change in the expected value of any score between minus one and one to twice the error. A bound on a single interval leaves joint statistics and long tails largely unconstrained.

Read [the error convention](../science/README.md#cost-and-error) and [the finite certificate](../science/bound.md#a-finite-frequency-certificate).

### M11 · What must a competing model reproduce?

Combine M02, M05 and M07–M10. State the optimization using the observed gap, ordinary entropy per click, arbitrary finite memory and no external timer. Identify what stays fixed when the drive increases, and why matching visible reversibility and variance leaves the main question open.

Read [the model and theorem](../science/README.md).

## Narrative and innovation

### M12 · Why does the fast signal retain weight?

Start from the transform in M07. Track its real pole and oscillating pair as the drive increases. Distinguish a small phase shift from a small amplitude, and explain why the first approximation must retain the phase for a later boundary calculation.

Read [the large-frequency expansion](../science/qubit.md#the-fast-oscillation-has-finite-weight).

### M13 · How can one gap probe two directions of time?

Use M04 and M05 to split a gap at an ordinary time. Length weighting introduces a factor of duration, which also appears when differentiating a Laplace transform. Connect the two pieces to conditional next-click transforms of the forward and reversed chains.

Read [the derivative identity, Eq. (2)](../science/bound.md#a-bound-with-no-state-count-parameter).

### M14 · Why do rare hidden states pose no obstacle?

From M13, each conditional transform is an average of complex numbers of modulus at most one. Show how this caps the forcing from counted channels in terms of total click intensity. No positive lower bound on individual state probabilities is needed.

Read [the conditional transforms](../science/bound.md#a-bound-with-no-state-count-parameter) and [their forcing](../science/bound.md#current-and-traffic).

### M15 · How does entropy limit the transform slope?

Combine M02 and M14. Separate net current from total traffic on each pair, use the real part of the equation to control squared differences, and bound the imaginary part with the entropy rate. Apply this in both time directions to remove the state count from the estimate.

Read [current and traffic](../science/bound.md#current-and-traffic) and [the research context](../references/RELATED_WORK.md).

### M16 · Why suppress very short gaps?

Use M10 and M15 to design a bounded score that alternates with bright and dark half-periods. Multiplication by a smooth cutoff turns each harmonic into a difference of transforms. Explain why integrating the slope and summing the odd harmonics gives a finite bound.

Read [the timing score, Eq. (3)](../science/bound.md#a-bounded-timing-score).

### M17 · Where does the quadratic cost come from?

Combine M12 and M16. The smooth part averages away while the aligned oscillation contributes the mean absolute cosine. Choose the cutoff rate before increasing the drive. A positive margin after the allowed error forces the square root of the cost to grow at least linearly.

Read [the score limit](../science/bound.md#a-bounded-timing-score) and [the theorem](../science/README.md#main-theorem).

### M18 · What can a finite frequency establish?

Apply M17 with frequency 64, half efficiency and gap error 0.05. Recover the positive entropy bound from the population score. Distinguish a numerical evaluation of an expectation from a confidence interval for one correlated time series.

When efficiency falls, combine M13–M17 with a second exponential cutoff. Explain how the forward and reverse weights cancel in the balanced-flow estimate and why the observed short-gap mass enters the bound. See [the discounted proof](../science/rare-clicks.md).

Read [the finite-frequency certificate](../science/bound.md#a-finite-frequency-certificate) and [its numerical evaluation](../verification/README.md#a-finite-example).

### M19 · How can an oscillator have a positive output?

Use the residue ratio from M12 to set complex coordinates around a ring. Explain how contracting the radius on the dark side gives a positive margin while the weighted initial average still reproduces the required residue. This prepares a classical realization.

Read [the deformed circle](../science/ring.md#a-positive-oscillating-output).

### M20 · Can both directions on the ring remain open?

Build on M19 by separating the sum and difference of the two neighboring rates. Identify which controls damping and which controls rotation. Check the smaller rate uniformly around the ring at fixed imperfect efficiency. This avoids a one-way edge in the underlying model.

Read [the uniform rate estimate, Eq. (4)](../science/ring.md#two-positive-rates-at-each-state).

### M21 · How does the oscillator become a clock?

Combine M05 and M19–M20. Integrate the positive output from each starting state and use those integrals to change coordinates. Verify the lost probability is exactly the click rate and the reset distribution has mass one. Fresh resets then reproduce independent gaps.

Read [the normalization and reset](../science/ring.md#turn-the-output-into-a-gap-law).

### M22 · How much entropy does the ring produce?

Combine M02, M20 and M21. Cancel stationary log weights only after summing flows. Neighbor rates grow quadratically with bounded ratios. The many other edges have small total rate and logarithmic ratios. Explain why the cost matches M17 in order despite the growing state count.

Use M18 to ask what changes when short gaps become rare. Separate the two slow states from the ring, combine their reset distributions and explain why the slow edge must be charged through its net current. See [the split simulator](../science/rare-simulator.md).

Read [the entropy budget](../science/ring.md#account-for-entropy).

### M23 · Why is perfect detection exceptional?

Use M06 and M21 to contrast isolated density zeros with the positive expansion for a finite classical gap. Couple the first ideal jump to a slightly less efficient detector to see how any fixed positive error restores a finite construction.

Read [the perfect detector case](../science/ring.md#perfect-detection).

### M24 · How can equilibrium generate several time scales?

Return to M02 and M04. Draw a fresh rate at every click and derive the different weights seen at ordinary times. Show that the stationary flow between two components is symmetric. This gives both the moment model of M09 and a candidate at the error threshold.

Read [the equilibrium redraw rule](../science/threshold.md#a-reversible-way-to-draw-a-gap).

### M25 · How far is the qubit from a Poisson source?

Using M12, integrate the absolute oscillation against its decaying envelope. The constant Fourier term recovers the same threshold as M17. Retaining the small phase controls the remaining terms well enough to distinguish a correction of inverse-frequency size.

Read [the distance estimate, Eq. (5)](../science/threshold.md#the-distance-to-one-exponential).

### M26 · Why is it cheap to remove a little slow mass?

At equality, M25 alone leaves the sign of the error unresolved. Follow the effect of reducing the slow component. Separate narrow regions around the cosine zeros from the rest and control the tail. This explains the cancellation of the leading change in absolute error.

Read [the slow-mass estimate, Eq. (6)](../science/threshold.md#equality-needs-a-one-sided-estimate).

### M27 · What does the first bright fringe buy?

Use M24 and M26 to place the removed probability in a fast exponential. Rescale time to resolve the first bright fringe and compare that improvement with the maximum possible loss on the tail. Its strict margin proves that two equilibrium states suffice at equality.

Read [the fast-mass argument](../science/threshold.md#equality-needs-a-one-sided-estimate).

### M28 · Which reversal makes the cost disappear?

Combine M08 and M21. Double the hidden model, reverse the silent dynamics in the second layer and exchange layers on every click. Check the reset rows and the flows under the layer swap. Identify why allowing a hidden direction to reverse changes the hypothesis of M17.

Read Seifert §II, Eq. (6), and [the two-layer construction](../science/reversal.md#a-hidden-direction-changes-the-answer).

### M29 · Which calculations test the argument independently?

Use M18, M22, M27 and M28 to connect the examples to their checks. Compare direct density-matrix evolution with residues and compare combined edge flows with the separate-channel estimate. Explain what the finite rings and quadrature can establish about particular parameters. Use the [three efficiency sequences](../verification/README.md#rare-detections) to compare growth, a bounded cost and decay.

Read [the verification guide](../verification/README.md#what-each-check-tests) and [the computations](../verification/verify.py).

### M30 · What does a reversible record certify?

Bring M11, M17, M22–M23 and M25–M29 together. Give the cost on both sides of the fixed-efficiency error threshold and at equality. Then use M18 and M22 to explain how the [inverse-square efficiency scale](../science/rare-clicks.md#joint-limit) separates divergent from vanishing cost under exact simulation. Explain how a record with no visible time arrow constrains a particular class of hidden dynamics, why the state count can grow freely, and why the result leaves detector heat and the optimal quadratic prefactor open.

Read [the complete theorem](../science/README.md#main-theorem), [the physical scope](../science/reversal.md#even-states) and [the literature comparison](../references/RELATED_WORK.md).
