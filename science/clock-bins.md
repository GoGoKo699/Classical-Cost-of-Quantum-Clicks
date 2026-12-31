# When a digital clock hides the entropy cost

[Overview](../README.md) · [Starting result](bound.md) · [Finite check](../verification/check_clock_bins.py)

The observer now receives only the integer floor(Bt/c) for a registered gap t. Both models pass through this same clock, reset at each click. This is different from subtracting two independently rounded time stamps. Keep the [stationary comparison](README.md), fixed efficiency 0 < η < 1, fixed c > 0 and fixed positive allowed total variation ε. Let B grow.

Put s = sin(c/2)/(c/2). Average over the orbit of angles (j+½)c modulo 2π for j starting at zero. Use its uniform finite average for rational c/(2π) and the circle average otherwise. Define

    D(c) = η |s| average(|cos|) / (1+η).

Below D(c) the least entropy production per registered click is Θ(B²). Above D(c) it is zero for all sufficiently large B. No endpoint assertion is required. In particular c = π gives zero. Approaching π through fixed irrational ratios gives a positive limiting threshold. These limits take high frequency first.

## What the clock keeps

The [gap expansion](qubit.md) gives the exponential background plus η exp(−bt) cos(Bt) up to vanishing integrated absolute error, with b = (1+η)/2. Put h = c/B. Replacing the envelope on bin j by its left value costs O(h) in summed absolute error by its integrable derivative. The oscillatory mass in that bin becomes

    h η exp(−bjh) s cos((j+½)c).

For any bounded Riemann-integrable function of the orbit angle, weighted sums with weights h exp(−bjh) tend to its orbit average divided by b. This follows by ordinary periodic averaging or irrational rotation equidistribution and summation by parts. The binned distance to the exponential therefore tends to D(c). A symmetric two-state chain switching at rate η and clicking at every switch gives the exponential at zero cost. The [exact simulator](ring.md) gives the quadratic upper bound even before rounding.

## Why a different slow background cannot help

Let w(u) be the sign of s cos(u+c/2), assigning zero at a tie. The optimal sign on bin j is w(jc). The corresponding function of continuous phase x = Bt is constant on each [jc,(j+1)c). Its time mean is the orbit mean μ of w. At a fixed cutoff M use the bounded score

    μ + (1−exp(−Mt)) (w(jc)−μ).

Replace t by jh to evaluate it from the report alone. This costs at most 2Mh. For the qubit its expectation tends to μ plus η |s| average(|cos|) times (1/b − 1/(b+M)). In this step s times the average cosine is zero, including when c is a multiple of 2π.

For every sequence of classical models costing o(B²), the mean score tends to μ. Here is the detail needed for clocks with irrational period ratios. Write x = jc + v with 0 ≤ v < c. The staircase is the function w(u−v) on coordinates (u,v) = (x mod 2π, x mod c). For irrational ratios the discontinuity set has zero area on this torus. Bound it above and below by continuous functions with integrals arbitrarily close, then approximate each uniformly by trigonometric polynomials and pad the bounds by the approximation error. The torus mean is μ. For rational ratios do this directly on the common period of the staircase, whose finitely many jumps have measure zero. These are pointwise bounds even at the jumps.

Every nonconstant frequency in a fixed approximant is a fixed nonzero number ω on the line after combining equal terms. Its expectation weighted by 1−exp(−Mt) is bounded by M(2+√(2S))/(B|ω|), by integrating the [transform derivative bound](bound.md) in the real direction. Thus the bounds squeeze the expectation of the centered weighted staircase to zero. Fix each approximant before sending B to infinity. No uniform lower bound on all irrational frequencies was assumed.

Let M grow after taking the limit. The score gap tends to twice D(c), so cost o(B²) is impossible below threshold, even along a subsequence. Charging only for the underlying dynamics and allowing arbitrarily many hidden states have both been preserved.
