# How much timing information does equilibrium miss?

Take the [stationary model](README.md) and the [rare detection limit](rare-clicks.md). Write f for the qubit density, p for the rival, η for efficiency, B for frequency and S for entropy produced per click. Use nats. As B grows and η tends to zero with log(1/η) = o(B), define

    J = ∫₀^∞ average_θ [(1 + a cos θ) log(1 + a cos θ)] dt,
    a = exp(−t/2),   θ uniform on [0,2π].

Every sequence with S = o(η B²) obeys liminf D(f || p)/η ≥ J. An equilibrium exponential density with rate equal to the slow pole attains J in the limit. Thus a tolerance ξη in forward relative entropy costs order η B² when 0 ≤ ξ < J and costs zero eventually when ξ > J. Equality remains open. Strict convexity gives positivity and the integrand is O(a²) at small a.

## Resolve time and phase

It suffices to examine subsequences with D = O(η). For m > 0 the discounted mass R = ∫exp(−mt)p(t)dt is O(η). The variational inequality for relative entropy with test −exp(−mt) gives D ≥ −O(η) + (1−1/e)R, using the quantum transform and the chord bound for the exponential.

Lift p(t)dt/η to the cylinder by adjoining θ = Bt modulo 2π. The mass bound gives vague subsequential limits on the closed half-line. For every nonzero integer j and 0 < m < L the integral of

    [exp(−mt) − exp(−Lt)] exp(ijθ)

against the lifted measures tends to zero. Integrate estimate (7) in [the localized proof](rare-clicks.md) at frequency jB. The bound is a constant times (η log(1/η) + √(Sη))/(Bη), which vanishes. Discount m/2 controls tails. Take L=m+1 and use uniqueness of the Laplace transform on discounted finite measures. Every nonconstant Fourier coefficient vanishes away from time zero. Thus there the limit is μ(dt) times uniform phase, even for singular μ. For the qubit the [three-pole estimate](rare-simulator.md) and periodic averaging give (1 + a cos θ) dt times uniform phase.

## Price the missing information

For any continuous compactly supported test u inside positive time use

    D(f || p) ≥ ∫ u f − ∫ (exp u − 1)p,

evaluating u at the lifted coordinates. Choose exp u = 1 + χ(t)a cos θ with continuous cutoff 0 ≤ χ ≤ 1 supported away from both ends. The second term divided by η tends to zero regardless of μ. Send χ to one on expanding intervals. The first term tends to J after scaling and passage to the local limit. Near zero the weighted logarithm is bounded since the interpolated factor lies between one and the target factor. At infinity it is O(a).

For attainment let b be the slow rate and p=b exp(−bt), a Poisson clock. Write f/p=A(1+u), where A is the slow residue divided by b and |u| ≤ C exp(−t/3) eventually. Normalization gives A=1+O(η), since b/η tends to one. Integrate x log x − x + 1 at x=f/p against p. On bounded intervals periodic averaging gives the answer after division by η. Beyond a sufficiently large T the quadratic bound near one gives a scaled remainder O(η + exp(−2T/3)). The [exact simulator](rare-simulator.md) supplies the costly side, including zero error. A vanishing cost ratio along any subsequence would contradict the lower threshold.

For M independent repetitions divergence adds, so the best low-cost log-score deficit crosses order one at M of order 1/η. This interpretation requires independent draws. The single-gap bound permits hidden correlations.

[Run the finite check](../verification/check_information_per_gap.py) · [Project home](../README.md)
