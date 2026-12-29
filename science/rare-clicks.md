# The entropy cost when detection becomes rare

[Model](README.md) · [Qubit law](qubit.md) · [Fixed-efficiency bound](bound.md) · [Exact simulation](rare-simulator.md)

At low efficiency a typical gap grows as the inverse efficiency. The oscillations still visible in gaps of order one carry only a small fraction of the probability. A classical simulator could concentrate its irreversible motion in precisely those rare gaps. How much can it save?

## Joint limit

**Theorem.** Use the [stationary comparison model](README.md#experiment-and-comparison). Let $`B\to\infty`$ and $`\eta\to0`$ along any sequence with $`\log(1/\eta)=o(B)`$. For each fixed $`0\le \xi\lt 2/\pi`$,

```math
\boxed{S_*(B,\eta,\xi\eta)=\Theta(\eta B^2).}
```

The lower bound uses only the total variation error in **one stationary gap**. The [upper bound](rare-simulator.md) reproduces the **whole stationary click process exactly**. Thus the same order holds for that stricter objective.

In particular at $`\eta=B^{-\alpha}`$ with fixed positive exponent the cost in nats per registered click has order $`B^{2-\alpha}`$. It diverges below exponent two, stays bounded above and away from zero at two and vanishes above two. This concerns the best autonomous classical explanation of the observed clicks. It gives no heat budget for the apparatus. At fixed nonzero error an [equilibrium approximation](rare-simulator.md#when-the-error-can-hide-the-fringes) eventually suffices, which is why the theorem scales the permitted error. The lower bound does not cover equality at the scaled endpoint or exponentially small efficiency in the drive frequency.

## Localizing the transform bound

Write $`F`$ for the gap transform of a classical rival, $`s=m+i\omega`$ with $`m\gt0`$, and $`R=F(m)`$. We prove

```math
|\omega F'(s)|
\le 2R+4eR\log(e/R)+2\sqrt{S R}.
\qquad (7)
```

Here $`e`$ is the base of the natural logarithm and $`0\lt R\le1`$. The transform mass $`R`$ discounts long gaps. The constant term in the [global estimate](bound.md#a-bound-with-no-state-count-parameter) stays of order one even when almost no short gaps occur.

Use the stationary inner product and adjoint from the global estimate. Put

```math
\begin{aligned}
h&=(sI-T)^{-1}r,& k&=(\bar s I-T^*)^{-1}\ell,\\
H&=(mI-T)^{-1}r,& K&=(mI-T^*)^{-1}\ell,
\qquad \ell=M^*\mathbf1.
\end{aligned}
```

These are forward and reverse conditional transforms. Positivity gives $`|h|\le H\le1`$ and $`|k|\le K\le1`$ entrywise. Both real columns are strictly positive by irreducibility and positive click intensity. Adjointness and the [Palm identity](bound.md#a-bound-with-no-state-count-parameter) give

```math
-\nu F'(s)=\langle k,h\rangle_\pi,\qquad
\langle K,r\rangle_\pi=\langle\ell,H\rangle_\pi=\nu R .
```

### A weighted estimate for differences

Write $`A_{ij}=\pi_i Q_{ij}`$ off the diagonal. Fix $`0\lt\delta\le1`$, set $`p=1+\delta`$ and abbreviate $`X_{ij}=H_i+H_j`$. Then

```math
\sum_{i\ne j} A_{ij} K_i
\frac{|h_j-h_i|^2}{X_{ij}^{1-\delta}}
\le \frac{4\nu R}{\delta}.
\qquad (8)
```

Replacing the weight $`K_i`$ by one replaces $`R`$ by one on the right. Both statements hold also with the two time directions exchanged and flows transposed.

To prove (8), view a complex number as a point in the plane. Along the segment from $`h_i`$ to $`h_j`$ the Hessian of $`|z|^p`$ has smaller eigenvalue $`p\delta|z|^{p-2}`$, at least $`p\delta/X_{ij}^{1-\delta}`$. Integrating the second derivative along the segment bounds the remainder after the linear term below by

```math
\frac{p\delta}{2 X_{ij}^{1-\delta}} |h_j-h_i|^2.
```

If the segment passes through zero, the singularity is integrable since $`p\gt1`$. The gradient at zero is zero, and a constant segment has zero remainder.

Sum these remainders with weights $`A_{ij}K_i`$. Their sum equals

```math
\sum_i\pi_i\left[
 (Q^*K)_i |h_i|^p
 -p K_i |h_i|^{p-2}\mathrm{Re}\big(\overline h_i(Qh)_i\big)
 \right].
```

The resolvent equations say $`Q^*K=mK-M^*(\mathbf1-K)\le mK`$ and $`Qh=sh-M(\mathbf1-h)`$. The two terms involving $`m`$ sum to a nonpositive quantity. The remaining forcing is bounded above by $`2p\sum_i\pi_i K_i r_i=2p\nu R`$, since $`|h_i|^{p-1}\le1`$. This proves (8). The unweighted estimate follows from $`Q^*\mathbf1=0`$. Reversing the full marked flows preserves intensity and the real gap transform, yielding the reverse estimates.

### Separating balanced flow from current

Orient each present edge so $`A_{ij}\ge A_{ji}`$. Write $`W=A_{ji}`$, $`J=A_{ij}-A_{ji}`$ and $`\Delta h=h_j-h_i`$, and use the same conventions for $`k`$. Sum each edge once from here onward. The edge contribution to $`\langle k,Qh\rangle_\pi`$ is

```math
-W\overline{\Delta k}\,\Delta h + J\overline{k_i}\,\Delta h .
```

The entropy inequality gives $`\sum J^2/A_{ij}\le\sigma`$, since $`A_{ij}`$ is the larger flow. Infinite entropy is immediate. Cauchy–Schwarz, $`|k_i|^2\le K_i`$ and (8) at $`\delta=1`$ bound the absolute sum of the current terms by $`2\sqrt{\sigma\nu R}`$.

For the balanced part set $`X=H_i+H_j`$, $`Y=K_i+K_j`$ on each edge. Replace both oriented flows by their minimum in (8) and in the unweighted estimate. We get

```math
\sum W Y\frac{|\Delta h|^2}{X^{1-\delta}}
 \le\frac{4\nu R}{\delta},\qquad
\sum W\frac{|\Delta h|^2}{X^{1-\delta}}
 \le\frac{4\nu}{\delta}.
```

Hölder interpolation with powers $`1-\delta`$ and $`\delta`$ yields

```math
\sum W (Y/X)^{1-\delta}|\Delta h|^2
\le \frac{4\nu R^{1-\delta}}{\delta}.
```

In the reverse estimate the weight is exactly reciprocal. Cauchy–Schwarz therefore bounds $`\sum W|\Delta k||\Delta h|`$ by this same right side. Choose $`\delta=1/\log(e/R)`$ so $`R^{1-\delta}\le eR`$. Finally $`|\langle k,M(\mathbf1-h)\rangle_\pi|\le2\nu R`$. Combining the estimates in $`s h=Qh+M(\mathbf1-h)`$ and dividing by $`\nu`$ proves (7).

## Detecting the small oscillatory signal

Take fixed $`0\lt m\lt L`$. Score a gap by

```math
W_{m,L}(t)=(e^{-mt}-e^{-Lt})\,\mathrm{sgn}(\cos Bt).
```

The two cutoffs suppress very short and very long gaps. Integrate (7) horizontally from $`m`$ to $`L`$ at each odd harmonic of $`B`$. Both $`R`$ and $`R\log(e/R)`$ decrease along the real cutoff interval, so the bound at its left endpoint suffices. The [square-wave summation](bound.md#a-bounded-timing-score) gives

```math
|\mathbb E_{\mathrm{cl}} W_{m,L}|
\le \frac{\pi(L-m)}{2B}
 \left[2R+4eR\log(e/R)+2\sqrt{SR}\right].
```

The [exact qubit transform](qubit.md#missed-detections) at fixed $`m`$ is $`O_m(\eta)`$. The error budget and boundedness of the discount imply $`R=O_{m,\xi}(\eta)`$ for any qualifying rival. By the [uniform residue estimates](rare-simulator.md#uniform-qubit-parameters), the rescaled quantum density differs from $`1+e^{-t/2}\cos Bt`$ by a term tending to zero in absolute integral against $`e^{-mt}`$. In particular the slow exponential tends to one on this weighted scale. Averaging over periods gives

```math
\lim \frac{\mathbb E_{\mathrm{qubit}}W_{m,L}}{\eta}
=\frac{2}{\pi}
 \left(\frac1{m+1/2}-\frac1{L+1/2}\right).
```

Choose a small positive $`m`$ and a large finite $`L`$ so this exceeds $`2\xi`$. The total variation budget changes the expected score by at most $`2\xi\eta`$. Therefore the classical score must exceed a positive constant times $`\eta`$ eventually. The first two terms in brackets are $`O(\eta\log(e/\eta))=o(B\eta)`$. The square root must supply order $`B\eta`$, proving $`S=\Omega(\eta B^2)`$.

No independence of successive classical gaps entered this argument. The [matching construction](rare-simulator.md) can nevertheless use independent gaps.
