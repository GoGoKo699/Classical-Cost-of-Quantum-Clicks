# Where equilibrium becomes possible

[Theorem](README.md) · [Gap asymptotics](qubit.md) · [Role of reversal](reversal.md)

The fast oscillation leaves a fixed distance between the qubit gap law and a smooth exponential. At the limiting distance itself, the sign of a small finite-frequency correction matters. A second exponential can exploit the first bright fringe.

## A reversible way to draw a gap

Choose component $`i`$ with probability $`w_i>0`$ after each click and wait at rate $`\lambda_i>0`$. At that click choose again, including the possibility of returning to the same component. The matrices and stationary probabilities are

```math
T=-\mathrm{diag}(\lambda),\quad M_{ij}=\lambda_i w_j,
\quad Q=T+M,\quad \pi_i\propto w_i/\lambda_i .
```

In stationarity the flow from $`i`$ to $`j`$ is proportional to $`w_{i} w_{j}`$. Detailed balance gives zero cost. The gap density is exactly $`\sum_i w_i\lambda_i e^{-\lambda_i t}`$. Component probabilities at a typical click and a typical time differ.

## The distance to one exponential

Let $`g(t)=\eta e^{-\eta t}`$, $`h(t)=\eta e^{-b_0t}`$ and $`b_0=(1+\eta)/2`$. By the [phase-retaining estimate](qubit.md),

```math
f_\eta-g=h(t)\cos(\omega t+\phi)+O_{L^1}(B^{-2}),
\quad \phi=O(B^{-1}).
```

We claim

```math
d_{\mathrm{TV}}(f_\eta,g)
=\frac{\eta}{\pi b_0}+O(B^{-2})=D_\eta+O(B^{-2}).
\qquad (5)
```

In the Fourier series of $`|\cos x|`$ the constant term is $`2/\pi`$ and the remaining terms are cosines of $`2nx`$ with coefficients of order $`n^{-2}`$. This follows by integrating separately on the two smooth pieces of one period. Against $`e^{-b_0t}`$ the integral of each such cosine is

```math
\frac{b_0\cos(2n\phi)-2n\omega\sin(2n\phi)}
{b_0^2+4n^2\omega^2}.
```

Using $`|\sin(2n\phi)|\le 2n|\phi|`$ makes this uniformly $`O(B^{-2})`$. Absolute summability proves (5). A one-state Poisson process therefore suffices for any fixed error strictly above $`D_\eta`$.

## Equality needs a one-sided estimate

Take $`c=\eta/8`$ and mix the slow rate $`\eta`$ with the fast rate $`2B`$. Use the reversible construction with gap density

```math
p_B(t)=(1-c/B)g(t)+(c/B)\,2B e^{-2Bt}.
```

We compare the integrated absolute errors in two steps.

**Remove slow mass.** Put $`u_B=f_\eta-g`$. Then

```math
B\int_0^\infty
\big(|u_B+cg/B|-|u_B|\big)\,dt\longrightarrow0 .
\qquad (6)
```

Replacing $`u_B`$ by $`v_B=h(t)\cos(\omega t+\phi)`$ costs $`O(B^{-1})`$ in (6). Away from $`|v_B|\le cg/B`$ the scaled integrand equals $`cg\,\mathrm{sgn}(v_B)`$, whose integral tends to zero by periodic averaging. On a fixed compact time interval, $`g/h`$ is bounded. The exceptional set occupies at most a constant times $`1/B`$ in measure, by counting periods and the width around each cosine zero. The residual there is bounded by $`2cg`$, which also controls the tail uniformly. This proves (6).

**Add fast mass.** Write $`a_B=u_B+cg/B`$. Substitute $`x=Bt`$ to obtain

```math
\begin{aligned}
&B\int_0^\infty
\left(|a_B-2ce^{-2Bt}|-|a_B|\right)dt\\
&\quad\longrightarrow
\int_0^\infty\left(
|\eta\cos x-2ce^{-2x}|-|\eta\cos x|\right)dx .
\end{aligned}
```

The exact residues give $`a_B(x/B)\to\eta\cos x`$ at every fixed $`x`$. The absolute difference after rescaling is bounded by $`2ce^{-2x}`$, so dominated convergence applies. On $`0\le x\le1`$, $`\eta\cos x\ge\eta\cos 1>2c`$, and the integrand is exactly $`-2ce^{-2x}`$. On the rest it is at most $`2ce^{-2x}`$. The limiting integral is at most $`-c(1-2e^{-2})\lt0`$.

Together with (5) and (6) this gives

```math
\limsup_{B\to\infty} B\big[d_{\mathrm{TV}}(p_B,f_\eta)-D_\eta\big]
\le -\tfrac{c}{2}(1-2e^{-2})\lt0 .
```

The two-state equilibrium model eventually beats the threshold itself. This proves attainability at equality without inferring the sign from a limiting distance alone.

At $`B=64`$ and $`\eta=1/2`$, the [numerical example](../verification/README.md) puts the single exponential just above the threshold and the mixture below it. The theorem makes no claim about the lowest crossover frequency.
