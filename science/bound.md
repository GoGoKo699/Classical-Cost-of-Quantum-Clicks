# Reading entropy production from one gap

[Theorem and notation](README.md) · [Quantum gap](qubit.md) · [Matching construction](ring.md)

The observer sees only waiting times. A narrow feature in their Fourier transform is informative only if it has appreciable weight. The estimate below bounds a change in this transform directly, even when the hidden chain has many modes.

## A bound with no state-count parameter

Let $`F(s)=\int_0^\infty e^{-st}p(t)\,dt`$ be the transform of one stationary classical gap. For $`\mathrm{Re}\,s\ge0`$,

```math
|\mathrm{Im}\,s|\,|F'(s)|\le 2+\sqrt{2S}.
\qquad (1)
```

To see why a derivative appears, imagine stopping at an ordinary time inside a gap of duration $`t`$. The chance of sampling that gap grows in proportion to $`t`$. The transform of its duration therefore contains the extra factor of time in $`-F'(s)`$. Its past and future parts can be studied separately.

For the proof, use the inner product $`\langle u,v\rangle_\pi=\sum_i\pi_i\overline{u_i}v_i`$. A star denotes the corresponding adjoint, so $`Q^*`$ reverses the stationary state dynamics. Define

```math
\ell=M^*\mathbf1,\qquad
h=(sI-T)^{-1}r,\quad
k=(\bar s I-T^*)^{-1}\ell .
```

The entries of $`h`$ are next-click transforms from the individual states. Reversing the marked flows gives a valid marked chain with rates $`Q^*,M^*`$ and the same click intensity. Its next-click transforms at the conjugate argument give $`k`$. In particular both vectors have entries of modulus at most one. The Palm formula gives

```math
F(s)=\frac{\langle \ell,h\rangle_\pi}{\nu},
\qquad -F'(s)=\frac{\langle k,h\rangle_\pi}{\nu}.
\qquad (2)
```

This follows by differentiating the resolvent, including on the imaginary axis by exponential decay.

## Current and traffic

For $`i\lt j`$ let $`J_{ij}=A_{ij}-A_{ji}`$ and $`U_{ij}=A_{ij}+A_{ji}`$. Skip absent pairs. Stationarity and pairing opposite directions give

```math
\begin{aligned}
E(h)&=-\mathrm{Re}\langle h,Qh\rangle_\pi
=\tfrac12\sum_{i\lt j}U_{ij}|h_j-h_i|^2,\\
\mathrm{Im}\langle h,Qh\rangle_\pi
&=\sum_{i\lt j}J_{ij}\,\mathrm{Im}(\overline h_i h_j).
\end{aligned}
```

The scalar inequality $`(x-y)\log(x/y)\ge2(x-y)^2/(x+y)`$ follows by integrating the derivative of $`\log u-2(u-1)/(u+1)`$ from one. Thus $`\sum J_{ij}^2/U_{ij}\le\sigma/2`$. Since $`|\mathrm{Im}(\overline h_i h_j)|\le|h_j-h_i|`$, weighted Cauchy–Schwarz gives

```math
|\mathrm{Im}\langle h,Qh\rangle_\pi|
\le\sqrt{\sigma E(h)} .
```

This uses the current estimate in [Gu's spectral argument](../references/RELATED_WORK.md). Here the conditional transform comes with an absolute bound on every component, including on rarely visited states.

The equation $`(sI-Q)h=M(\mathbf1-h)`$ has forcing with

```math
|\langle h,M(\mathbf1-h)\rangle_\pi|\le 2\nu .
```

Taking the real part gives $`E(h)\le2\nu`$. Taking the imaginary part now yields

```math
|\mathrm{Im}\,s|\,\|h\|_\pi^2
\le 2\nu+\sqrt{2\sigma\nu}.
```

The reversed chain has the same entropy production, so the same estimate holds for $`k`$. Cauchy–Schwarz in (2) proves (1). If the cost is infinite the bound is vacuous.

**Why use the full generator?** In a symmetric three-state ring with unit rates both ways, mark only clockwise jumps. The underlying chain has zero cost and the gap is exponential of rate one. The silent off-diagonal transitions all run counterclockwise. Computing entropy from those transitions alone would charge a one-way current that is absent from the actual generator.

For [rare registered jumps](rare-clicks.md#localizing-the-transform-bound) the mass of short gaps can vanish. Weighting the estimates in each direction by the conditional transform in the opposite direction then gives a stronger inequality.

## A bounded timing score

For a positive cutoff rate $`m`$, assign a gap the score

```math
W_m(t)=(1-e^{-mt})\,\mathrm{sgn}(\cos Bt).
```

Very short gaps receive little weight. At later times the sign resolves successive bright and dark half-periods. For a classical rival,

```math
|\mathbb E_p W_m|\le
\frac{\pi m}{2B}(2+\sqrt{2S}).
\qquad (3)
```

Indeed the square wave has only odd cosine harmonics, with coefficient $`4(-1)^j/[\pi(2j+1)]`$ at $`n=2j+1`$. Multiplication by the cutoff replaces the transform by $`F(inB)-F(m+inB)`$. Integrating (1) horizontally bounds this difference by $`m(2+\sqrt{2S})/(nB)`$. Sum using $`\sum_{n\ \mathrm{odd},\,n>0}n^{-2}=\pi^2/8`$. To justify the step, use the Fejér means first. They are bounded by one, converge away from the countable discontinuity set and only decrease coefficient magnitudes. The gap has a density.

For the qubit, the [large-frequency expansion](qubit.md) gives

```math
\lim_{B\to\infty}\mathbb E_{f_\eta}W_m
=\frac{2\eta}{\pi}
\left(\frac1{b_0}-\frac1{b_0+m}\right),
\qquad b_0=\frac{1+\eta}{2}.
```

The square wave averages to zero against the smooth part. Its product with the cosine averages to $`2/\pi`$. Both statements follow by partitioning a bounded interval into periods and controlling the integrable tails. As $`m`$ increases the displayed limit approaches $`2D_\eta`$.

At error $`\varepsilon\lt D_\eta`$, first fix a finite $`m`$ making the limit larger than $`2\varepsilon`$. Since the score is bounded by one, the rival loses at most $`2\varepsilon`$ in expectation. Inequality (3) forces $`S=\Omega(B^2)`$ for all sufficiently large $`B`$.

## A finite-frequency certificate

Write $`[x]_+=\max(x,0)`$. At any frequency the same reasoning gives

```math
S\ge\frac12\left[
\frac{2B}{\pi m}\left(|\mathbb E_{f_\eta}W_m|-2\varepsilon\right)
-2\right]_+^2 .
```

At $`B=64,\ \eta=1/2,\ m=1`$ the numerical score is about 0.242318. At gap error 0.05 this gives about **7.21 nats per click**. The [checks](../verification/README.md) compare two evaluations of the score. This is a population inequality. A finite-sample confidence statement for a single correlated record would require additional sampling assumptions.

## When a digital clock hides the entropy cost

For a clock that rounds each gap down to multiples of c/B, the threshold for a quadratic simulation cost depends on whether c is commensurate with a cycle. Half-period bins can erase the entire leading cost. See the [derivation and assumptions](clock-bins.md).
