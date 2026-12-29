# A finite simulator with reverse transitions

[Theorem](README.md) · [Lower bound](bound.md) · [Error threshold](threshold.md)

A one-way clock can reproduce oscillations but incurs infinite ordinary entropy production. We construct a ring that runs in both directions and resets at every click. A small change in radius of the complex points used to specify the rates keeps every click intensity positive.

Fix $`0\lt\eta\lt1`$ throughout the construction. All estimates below are uniform in the ring index for sufficiently large $`B`$ at this fixed efficiency. Use the poles and coefficients from the [qubit calculation](qubit.md),

```math
f_\eta(t)=C[e^{-at}+e^{-bt}\mathrm{Re}(z_0e^{i\omega t})],
\qquad d=b-a\longrightarrow(1-\eta)/2>0 .
```

The subscript in $`z_0`$ denotes the prescribed residue ratio. We will call the ring coordinates $`v_j`$.

## A positive oscillating output

Take an even number of states and a mesh angle given by

```math
N=2\left\lceil 2\pi\omega/d\right\rceil,\qquad
\theta=2\pi/N,\qquad \kappa=d/4 .
```

All indices are modulo $`N`$. Choose a probability row $`w`$ with mass $`1-B^{-2}`$ at zero plus $`B^{-2}`$ times the uniform distribution. Define

```math
u_j=\exp\left(ij\theta+
  \frac{\kappa}{\omega}(\cos(j\theta)-1)\right),\qquad
v_j=\frac{z_0u_j}{wu},\qquad y_j=1+\mathrm{Re}\,v_j .
```

Thus $`wv=z_0`$. The normalization satisfies $`wu=1+O(B^{-2})`$ since $`u_0=1`$ and all moduli are at most one. The prefactor $`z_0/(wu)`$ has modulus $`1+O(B^{-2})`$ and argument $`O(B^{-1})`$.

On the half-circle with $`\cos(j\theta)\ge0`$, the real part of $`v_j`$ is at least $`-O(B^{-1})`$. On the other half its modulus is at most $`(1+O(B^{-2}))e^{-\kappa/\omega}`$. Consequently $`y_j`$ is bounded above by a constant and below by a positive constant times $`1/B`$. A circle of constant radius would lack this margin at the dark fringe.

## Two positive rates at each state

We seek a row generator $`G`$ with forward and backward rates $`p_j,q_j`$ such that $`Gv=(-d+i\omega)v`$. Divide row $`j`$ by $`v_j`$. With $`x=j\theta`$ and $`R_\pm=v_{j\pm1}/v_j`$, solve the two real equations contained in

```math
p_j(R_+-1)+q_j(R_--1)=-d+i\omega .
\qquad (4)
```

Here is a uniform invertibility and sign check. Write $`A=(p_j+q_j)\theta^2/2`$ and $`D=(p_j-q_j)\theta/\omega`$. The two complex coefficients of $`A,D`$ are

```math
\frac{R_++R_--2}{\theta^2},
\qquad \frac{\omega(R_+-R_-)}{2\theta}.
```

Scale the imaginary equation by $`1/\omega`$. Taylor expansion gives the real system

```math
\begin{pmatrix}
-1+O(\omega^{-1}) &-\kappa\sin x+O(\omega^{-1})\\
O(\omega^{-2}) &1+O(\omega^{-2})
\end{pmatrix}
\binom{A}{D}=\binom{-d}{1}.
```

Indeed the two differences are centered approximations to $`u''(x)/u(x)`$ and $`\omega u'(x)/u(x)`$, with errors $`O(\theta^2)`$ and $`O(\omega\theta^2)`$. The logarithmic derivative is $`i-\kappa\sin x/\omega`$, and the next four derivatives of the interpolating function are uniformly bounded while its modulus stays away from zero. This also controls the small imaginary entry after rescaling.

The determinant tends uniformly to minus one. Hence $`D=1+O(\omega^{-2})`$ and $`A=d-\kappa\sin x+O(\omega^{-1})`$. Both rates times $`\theta^2`$ are positive because

```math
\theta^2(p_j,q_j)=
\left(A+\tfrac12 D\omega\theta,\,
      A-\tfrac12 D\omega\theta\right)
```

and $`\omega\theta=d/2+O(\omega^{-1})`$. The smaller entry is at least $`d/2+O(\omega^{-1})`$. Both rates are therefore of order $`B^2`$. Equation (4) itself is solved exactly. The expansion only verifies the signs and sizes.

## Turn the output into a gap law

The nonnegative output above satisfies $`Cw e^{(G-aI)t}y=f_\eta(t)`$. This follows by evolving the constant vector and the eigenvector $`v`$ separately. Integrating the output from each starting state gives a column

```math
H=(aI-G)^{-1}y,\qquad
H_j=\frac1a+\mathrm{Re}\frac{v_j}{b-i\omega}.
```

All its entries are bounded above and bounded away from zero. Put $`V=\mathrm{diag}(H)`$ and set

```math
\begin{aligned}
T&=V^{-1}(G-aI)V,\qquad r=V^{-1}y,\\
\alpha&=CwV,\qquad M=r\alpha,\qquad Q=T+M .
\end{aligned}
```

We have $`T\mathbf1=-r`$, $`\alpha\mathbf1=CwH=1`$ by normalization of the target, and nonnegative off-diagonal rates. The irreducible generator $`Q`$ with counted channels $`M`$ resets to $`\alpha`$ at every click, including counted returns to the same state. The waiting density is exactly $`\alpha e^{Tt}r=f_\eta(t)`$. The resulting stationary renewal process thus reproduces the full stationary click stream.

## Account for entropy

At stationarity the terms in $`\log\pi_i-\log\pi_j`$ in the entropy rate cancel upon summing the directed flows. Hence

```math
\sigma=\sum_{i\ne j}\pi_i Q_{ij}\log(Q_{ij}/Q_{ji}).
```

On neighbor pairs the silent rates after scaling are still of order $`B^2`$ in both directions, and the extra reset rates are bounded. Their ratios are bounded, so these terms contribute at most $`O(B^2)`$ in total after weighting by $`\pi`$. For other pairs both directions use $`r_i\alpha_j`$ or its reverse. The smallest $`r_i`$ is at least a constant times $`1/B`$, and the smallest $`\alpha_j`$ is at least a constant times $`B^{-3}`$. Log ratios are therefore $`O(\log B)`$ in magnitude. The total outgoing reset rate at each state is bounded.

The click intensity is $`\eta`$ by the reproduced mean gap. We obtain $`S=O_\eta(B^2)`$ with $`O_\eta(B)`$ states and peak total rate $`O_\eta(B^2)`$. These bounds count states and rates, with real-valued parameters specified exactly. No bound on digital precision is assumed.

The [rare-detection simulator](rare-simulator.md#the-fast-block) uses the same positive rate equations for a subdensity, reserving long waits for two additional states. This avoids running the ring for the whole time between widely separated registered jumps.

## Perfect detection

For fixed positive error and $`\eta=1`$, choose a fixed auxiliary efficiency $`\eta'\lt1`$ with $`1-\eta'\le\varepsilon`$. Couple the ideal first gap and its geometric sum using the same first jump. They agree whenever that jump is detected, giving the stated TV guarantee. Apply the construction at $`\eta'`$.

For exact matching this argument cannot work. The ideal density vanishes at isolated positive times. Any proper finite classical gap has a strictly positive density at every positive time. Indeed take $`c>\max_i(-T_{ii})`$ and expand $`e^{Tt}=e^{-ct}\sum_{n\ge0}(I+T/c)^n(ct)^n/n!`$. Every term after multiplication by $`\alpha,r`$ is nonnegative and at least one is positive for all $`t>0`$. Both densities are continuous, so equality almost everywhere would imply equality even at their zeros.

[Next, locate the transition to zero cost.](threshold.md)
