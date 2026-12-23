# What one gap remembers

[Overview](../README.md) · [Theorem and model](README.md) · [Classical inequality](bound.md)

Place a tick at every registered detection. Start the stopwatch at a tick chosen from a long stationary record. This gives a **Palm gap**, the time until the next tick. Starting instead at a uniformly sampled time favors longer intervals.

## Projector monitoring

Use time units in which the ideal stationary jump rate is one. The Hamiltonian, jump operator and dimensionless frequency obey

```math
H=\frac{\Omega X}{2},\quad L=\sqrt{2}\,|0\rangle\langle0|,
\quad \Omega=\sqrt{1+B^2},\quad B>0 .
```

Here $`X`$ flips the two basis states. The master equation has Hamiltonian part $`-i[H,\rho]`$ and dissipator $`L\rho L^\dagger-\{L^\dagger L,\rho\}/2`$. The stationary state $`I/2`$ has jump rate one. Every jump projects the system back to the bright state $`|0\rangle`$. The drive then rotates population away from it and back again. See [the monitoring model and its origin](../references/RELATED_WORK.md).

With no jump, the unnormalized state evolves under $`-iH-L^\dagger L/2`$. Its bright amplitude solves

```math
u''+u'+\tfrac14\Omega^2 u=0,\qquad
u(0)=1,\quad u'(0)=-1.
```

The first jump density is twice its squared modulus,

```math
f_1(t)=2e^{-t}\left(\cos\frac{Bt}{2}
-\frac{1}{B}\sin\frac{Bt}{2}\right)^2 .
```

The positive-time zeros at perfect efficiency will matter for exact simulation.

## Missed detections

Register each jump independently with probability $`0\lt\eta\le 1`$. A missed jump still resets the state. Successive registered gaps are independent sums of a geometric number of ideal gaps. Write $`F_\eta(s)`$ for the Laplace transform of the density $`f_\eta`$. Direct integration followed by the geometric sum gives

```math
\begin{aligned}
F_\eta&=\frac{\eta F_1}{1-(1-\eta)F_1}=\frac{N}{P},\\
N(s)&=\eta(2s^2+2s+\Omega^2),\\
P(s)&=s(s+1)(s+2\eta)+\Omega^2(s+\eta).
\end{aligned}
```

Two derivatives at zero give the following gap statistics.

| Statistic | Value |
| --- | --- |
| Mean | $`1/\eta`$ |
| Variance divided by mean squared | $`1+2\eta/(1+B^2)`$ |
| Density at the origin | $`2\eta`$ |

Thus the relative variance approaches one from above. Even at finite frequency these two moments admit a reversible explanation. For a mixture of exponentials with random component mean $`U`$, the squared coefficient of variation is $`1+2\,\mathrm{Var}(U)/(\mathbb E U)^2`$. Take the two means $`(1\pm\sqrt{\eta}/\Omega)/\eta`$ with equal weights and use the [equilibrium redraw construction](threshold.md).

The entire stationary point pattern is invariant under time reversal. Around an ordinary time, draw a length-biased gap, place the origin uniformly inside it and extend with independent ordinary gaps on both sides. Reflection preserves this construction. Any cost certified here must therefore use more than comparing the forward and reversed click records.

## The fast oscillation has finite weight

Fix the efficiency and take $`B`$ large. Label the simple roots of $`P`$ by $`-a,-b\pm i\omega`$ with $`\omega>0`$. Let $`b_0=(1+\eta)/2`$. Then

```math
a=\eta+O(B^{-2}),\quad b=b_0+O(B^{-2}),
\quad \omega=B+O(B^{-1}).
```

Indeed, divide the polynomial by $`\Omega^2`$. The simple root near $`-\eta`$ is analytic in $`\Omega^{-2}`$ by the implicit function theorem. Comparing the two leading coefficients and the constant term gives $`2b=1+2\eta-a`$ and $`a(b^2+\omega^2)=\eta\Omega^2`$. In particular the remaining pair is complex for large $`B`$.

Let $`C=N(-a)/P'(-a)`$ and write

```math
f_\eta(t)=C\left[e^{-at}+
 e^{-bt}\mathrm{Re}\left(z_0 e^{i\omega t}\right)\right].
```

The residue formula gives $`C=\eta+O(B^{-2})`$. Evaluating the density and its derivative at zero gives

```math
C(1+\mathrm{Re}\,z_0)=2\eta,\qquad
C(a+b\,\mathrm{Re}\,z_0+\omega\,\mathrm{Im}\,z_0)=4\eta^2 .
```

The derivative follows by expanding $`F_\eta`$ at infinity. Hence $`\mathrm{Re}\,z_0=1+O(B^{-2})`$, $`\mathrm{Im}\,z_0=O(B^{-1})`$. Two useful forms follow, with all errors in the integrated absolute norm on the positive half-line.

```math
\begin{aligned}
g(t)&=\eta e^{-\eta t},\qquad \phi=\arg z_0,\\
f_\eta(t)&=g(t)+\eta e^{-b_0t}\cos(\omega t+\phi)
                 +O_{L^1}(B^{-2})\\
&=g(t)+\eta e^{-b_0t}\cos(Bt)+O_{L^1}(B^{-1}).
\end{aligned}
```

For the first line of approximation use $`|z_0|=1+O(B^{-2})`$ and integrate the change of an exponential with its rate. The second costs at most a constant times the integral of $`(1+t)e^{-b_0t}/B`$. Retaining the phase in the first estimate makes the [equality case](threshold.md) accessible.

The broad envelope determines the mean waiting time. The fine fringes persist inside it. The next step is to show how a classical generator pays for those fringes in [entropy per click](bound.md).
