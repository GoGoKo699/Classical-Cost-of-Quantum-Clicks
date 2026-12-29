# An exact simulator that spends little time on the ring

[Joint limit and lower bound](rare-clicks.md) · [Ring equations](ring.md) · [Checks](../verification/README.md#rare-detections)

The fast motion only needs to generate the oscillatory part of the observed law and enough background to keep its density positive. Most intervals are long. We let two slow states account for the remaining probability. Both parts must reset to a common initial distribution if the simulator is to reproduce the entire stationary record.

## Uniform qubit parameters

Use the [three-pole expression](qubit.md#the-fast-oscillation-has-finite-weight) for the registered density,

```math
 f_\eta(t)=C\left[e^{-at}+e^{-bt}\mathrm{Re}(z_0 e^{i\omega t})\right].
```

Here $`\omega`$ denotes the physical pole frequency. In the joint limit of small efficiency and large $`B`$, we need relative control of the small parameters. Put $`a=\eta u`$ in the equation $`P(-a)=0`$ for the qubit denominator. Division by $`\eta(1+B^2)`$ gives

```math
1-u=\frac{\eta u(1-\eta u)(2-u)}{1+B^2}.
```

The root near one is regular by the implicit function theorem in $`\eta`$ and $`1/(1+B^2)`$. Thus $`a=\eta+O(\eta^2/B^2)`$. Comparing coefficients gives $`2b=1+2\eta-a`$ and $`b^2+\omega^2=(1+B^2)/u`$, so the other two roots are nonreal and $`\omega=B+O(B^{-1})`$. The real-pole residue $`C=N(-a)/P'(-a)`$ satisfies $`C/\eta=1+O(B^{-2})`$ by dividing numerator and denominator by their leading factors. The density and slope at zero then give

```math
\mathrm{Re}\,z_0=1+O(B^{-2}),\qquad
\mathrm{Im}\,z_0=O(B^{-1}).
```

All bounds hold for sufficiently small positive efficiency and sufficiently large frequency with uniform constants. In particular, on a fixed exponentially discounted time interval in the sense of [the lower bound](rare-clicks.md#detecting-the-small-oscillatory-signal), replacing the slow exponential by one costs at most the discount integral of $`at`$. Replacing the oscillating exponential by its limiting envelope and frequency costs at most a constant times the discount integral of $`(1+t)(\eta+1/B)`$.

## When the error can hide the fringes

The real-pole residue estimate improves to $`C/\eta=1+O(\eta/B^2)`$ since the corrections to the leading numerator and denominator after dividing out efficiency are both $`O(\eta)`$. Together with the expansion of $`a`$, this bounds the integrated absolute difference between $`C e^{-at}`$ and $`\eta e^{-\eta t}`$ by $`O(\eta/B^2)`$. For the oscillatory term, divide by efficiency, replace its envelope by $`e^{-t/2}`$ and its phase by $`Bt`$. The integrated absolute error after this division is $`O(\eta+1/B)`$ by the uniform estimates.

The period average of the absolute cosine is $`2/\pi`$ and the limiting envelope integrates to two. Taking half the integrated absolute difference gives

```math
d_{\mathrm{TV}}(f_\eta,\eta e^{-\eta t})=(2/\pi+o(1))\eta.
```

Thus a one-state Poisson model has zero cost and qualifies for every fixed scaled error coefficient strictly above $`2/\pi`$ eventually. This estimate leaves the sign at equality open. The [fixed-efficiency boundary argument](threshold.md) treats a different limiting order.

## Split the density

Fix $`\gamma=1/4`$, $`C_f=C(1-10^{-3}/B)`$ and $`z_f=Cz_0/C_f`$. Define two subdensities

```math
\begin{aligned}
f_f(t)&=C_f[e^{-\gamma t}+e^{-bt}\mathrm{Re}(z_fe^{i\omega t})],\\
f_s(t)&=C e^{-at}-C_f e^{-\gamma t}.
\end{aligned}
```

Their sum is exact. The small reduction in $`C_f`$ gives the slow component a strictly positive initial density, opening the reverse transitions needed for finite entropy. We verify positivity of the fast component by realizing it on a ring.

### The fast block

Use the [bidirectional rate construction](ring.md#a-positive-oscillating-output) with killing exponent $`\gamma`$ in place of $`a`$, residue ratio $`z_f`$ in place of $`z_0`$ and amplitude $`C_f`$. Now $`d=b-\gamma\to1/4`$ and $`\kappa=d/4\to1/16`$. The mesh, deformation, initial probability row $`w`$ and vector $`u`$ are those in the ring construction. The complex vector $`v=z_fu/(wu)`$ obeys

```math
|z_f/(wu)|=1+10^{-3}/B+O(B^{-2}).
```

On the dark half-circle the deformation factor is at most $`e^{-\kappa/\omega}`$, and $`1/16\gt10^{-3}`$. Consequently $`y=\mathbf1+\mathrm{Re}\,v`$ is bounded below there by a positive constant times $`1/B`$. On the other half-circle the extra phase is $`O(B^{-1})`$ and the output stays above a fixed positive constant. The ratios of neighboring coordinates are independent of the overall multiplier. The [two rate equations](ring.md#two-positive-rates-at-each-state) therefore give positive rates of order $`B^2`$ uniformly, since $`d`$ stays in a compact interval away from zero.

For the resulting ring generator $`G`$, use

```math
\begin{aligned}
H&=\gamma^{-1}\mathbf1+\mathrm{Re}\big(v/(b-i\omega)\big),\qquad V=\mathrm{diag}(H),\\
T_f&=V^{-1}(G-\gamma I)V,\qquad
r_f=V^{-1}y,\qquad \alpha_f=C_f w V .
\end{aligned}
```

The entries of $`H`$ stay bounded above and away from zero. As in the [ring normalization](ring.md#turn-the-output-into-a-gap-law), $`T_f\mathbf1=-r_f`$ and $`\alpha_f e^{T_ft}r_f=f_f(t)`$. Keep the subprobability row as written. Its mass is the integral of $`f_f`$. Both this integral and its first time moment are $`O(\eta)`$ because both decay rates are bounded away from zero. Each entry of $`r_f`$ lies between a positive constant times $`1/B`$ and a constant. Each entry of $`\alpha_f`$ is at least a positive constant times $`\eta/B^3`$, by the uniform part of $`w`$ on the $`O(B)`$ sites.

### The slow block

Let $`U=C/a-C_f/\gamma`$ and $`L=C-C_f`$ be the mass and initial value of the slow density. Use two states A and D with

```math
\begin{aligned}
\alpha_D&=\frac{L}{2a},\qquad
\alpha_A=U-\alpha_D,\qquad
r_A=\frac{L}{2\alpha_A},\qquad r_D=a,\\
T_s&=\begin{pmatrix}-\gamma&\gamma-r_A\\0&-a\end{pmatrix}.
\end{aligned}
```

Then $`\alpha_D=\Theta(B^{-1})`$, $`\alpha_A\to1`$ and $`r_A=\Theta(\eta/B)`$. The silent transition from A to D has strictly positive rate. The block is transient and its absorption rates are the negative row sums. Its generated subdensity is a linear combination of the exponentials with rates $`\gamma`$ and $`a`$. It has integral $`U`$ and initial value $`\alpha_A r_A+\alpha_D a=L`$. Since the rates differ, these two data identify the coefficients uniquely and give exactly $`f_s`$.

## One reset for both blocks

Form $`T=T_s\oplus T_f`$, concatenate the reset rows to $`\alpha`$ and put $`r=-T\mathbf1`$. Normalization of the full gap law gives $`\alpha\mathbf1=1`$. Take $`M=r\alpha`$ and $`Q=T+M`$. Every reset entry is positive and the generator is irreducible. Counting a reset, including a possible self-click, prepares the same row independently of the previous state. The gaps are therefore independent with density $`f_\eta`$. Starting in stationarity gives the corresponding stationary renewal process, including its length-biased gap around the time origin.

## Entropy per registered click

The expected occupation row during one gap is $`\mu=\alpha(-T)^{-1}`$. Indeed $`\mu r=1`$ and $`\mu Q=0`$, so $`\mu=\pi/\nu`$. Stationarity cancels the log occupation terms, leaving

```math
 S=\sum_{i\ne j}\mu_i Q_{ij}\log(Q_{ij}/Q_{ji}).
```

- **Ring neighbors.** Total ring occupation per click is the first time moment of $`f_f`$, hence $`O(\eta)`$. Neighbor rates in both directions are of order $`B^2`$ with bounded ratios. Their cost is $`O(\eta B^2)`$.
- **Other edges touching the ring.** They use only reset rates. The positive lower bounds on rates and reset weights make absolute log ratios $`O(\log(B/\eta))`$. Reset flow into the ring sums to the ring reset mass, since $`\mu r=1`$. Reset flow out of ring states has the same order by the occupation bound. Together these edges cost at most $`O(\eta\log(B/\eta))`$.
- **The slow edge.** Combine the two directions before bounding them. The net current between A and D balances the net flow between A and the ring, so its absolute value is $`O(\eta)`$. The forward rate is of order one, while the reverse rate $`a\alpha_A`$ is of order $`\eta`$. Their paired term has magnitude $`O(\eta\log(1/\eta))`$. The individual flows can be of order one and bounding them separately would lose the result.

Thus the exact simulator costs $`O(\eta[B^2+\log(B/\eta)])`$ per registered click. Under the [stated joint limit](rare-clicks.md#joint-limit) this matches the lower bound in order. It uses $`O(B)`$ states, peak rates $`O(B^2)`$ and exact real parameters. No cost for representing small rates digitally has been included.
