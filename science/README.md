# The cost of reproducing a waiting law

[Project overview](../README.md) · [Physical source](qubit.md) · [Literature](../references/RELATED_WORK.md)

A list of time stamps from a monitored qubit has no visible arrow of time. Does it admit an equilibrium explanation? The answer depends on how closely one insists on matching the oscillations in the time between successive clicks.

## How much timing information does equilibrium miss?

With rare detections, the best low-dissipation model loses a sharp amount of log likelihood per registered gap, giving a crossover at inverse efficiency for independent gaps.

[Read the argument](information-per-gap.md) · [Check the example](../verification/check_information_per_gap.py)

## Experiment and comparison

Take the [stationary qubit](qubit.md) with projector jump $`\sqrt 2\,|0\rangle\langle0|`$, Hamiltonian $`\sqrt{1+B^2}\,X/2`$ and independent detection efficiency $`0\lt\eta\le 1`$. The ideal-detector gap frequency $`B`$ is measured relative to the ideal stationary event rate. Increasing it increases the required drive and the timing resolution needed to resolve one period.

Compare the density $`f_\eta`$ of a typical completed gap with that of any stationary autonomous classical Markov arrival process. The rival may choose its state count, rates and marked transitions separately for each parameter pair. It knows the target law and generates the observed clicks directly. Its internal dynamics have no external clock, and all states are even under time reversal.

Use a finite irreducible row generator $`Q`$ with stationary row $`\pi`$. For $`i\ne j`$, choose a counted rate $`0\le M_{ij}\le Q_{ij}`$. A jump is counted with the corresponding branching probability. The rate $`M_{ii}\ge 0`$ generates clicks without a state change. Conditional on the present state all these channels compete as exponential clocks. Set

```math
T=Q-M,\quad r=M\mathbf 1,\quad \nu=\pi r>0,
\qquad \alpha=\pi M/\nu .
```

A click sampled in proportion to its stationary occurrence leaves state distribution $`\alpha`$. Suppressing the counted channels without restoring their lost probability gives the no-click generator $`T`$. The classical gap density is

```math
p(t)=\alpha e^{Tt}r,\qquad t\ge 0 .
```

A count is reachable from every state, so on some common finite time interval there is a strictly positive minimum probability of a click. Iterating gives an exponential tail. This ensures normalization and justifies the transforms below. The hidden state may carry information across any number of clicks. No independence assumption enters this marginal formula.

## Cost and error

With flow $`A_{ij}=\pi_{i} Q_{ij}`$ for distinct states, use natural logarithms and define

```math
\sigma=\sum_{i\lt j}(A_{ij}-A_{ji})
             \log\frac{A_{ij}}{A_{ji}},
\qquad S=\sigma/\nu .
```

A pair with both flows zero contributes zero. A strictly one-way pair gives infinite cost. This is ordinary stationary entropy production of the **underlying chain** per detected click. The formula combines parallel transition mechanisms before taking logarithms. It charges no extra cost for the readout or storage of marks. An equilibrium generator has $`S=0`$ by detailed balance.

Let $`S_*(B,\eta,\varepsilon)`$ be the infimum over these rivals with

```math
d_{\mathrm{TV}}(p,f_\eta)=
\frac12\int_0^\infty |p(t)-f_\eta(t)|\,dt\le\varepsilon .
```

No constraint on the rival's mean or number of hidden states is needed. Approximation concerns **one stationary gap**. An unbounded sequence of repeated trials could distinguish two different gap laws even at small positive error.

## Main theorem

Fix $`\eta`$ and $`0\le\varepsilon\le1`$ independently of $`B`$. Define

```math
D_\eta=\frac{2\eta}{\pi(1+\eta)} .
```

Here and below the scalar $`\pi`$ in numerical constants is the circle constant. As $`B\to\infty`$ the following conclusions hold.

| Gap requirement | Infimum of nats per click |
| --- | --- |
| $`0\lt\varepsilon\lt D_\eta`$ | $`\Theta_{\eta,\varepsilon}(B^2)`$ |
| $`\varepsilon=0,\ 0\lt\eta\lt1`$ | $`\Theta_\eta(B^2)`$ |
| $`\varepsilon=0,\ \eta=1`$ | No finite realization for any $`B>0`$ |
| $`\varepsilon\ge D_\eta`$ | Zero, attained for all sufficiently large $`B`$ |

The constants need not be uniform as efficiency or error approaches an endpoint. The threshold locates the change in order. The optimal quadratic prefactor remains open.

## Decreasing efficiency

The [joint-limit theorem](rare-clicks.md#joint-limit) identifies what happens when the detector becomes less efficient as the drive increases. For $`\eta\to0`$ with $`\log(1/\eta)=o(B)`$ and each fixed $`0\le\xi\lt 2/\pi`$, the cost at gap error $`\xi\eta`$ has order $`\eta B^2`$. The exact full record has this same cost order. This includes the change from diverging to vanishing entropy per click at inverse-square efficiency. The coefficient $`2/\pi`$ is the limit of $`D_\eta/\eta`$. No uniform estimate at equality is used.

## Proof route

1. [The observed gap](qubit.md) has a smooth exponential envelope and an oscillation of nonvanishing integrated weight.
2. [A transform inequality](bound.md) limits the response of any marked classical chain. A bounded score then forces quadratic entropy production below the threshold.
3. [A bidirectional ring](ring.md) realizes the exact imperfect-detector renewal law with linear state count and quadratic cost. A coupling handles positive error at perfect detection.
4. [The boundary argument](threshold.md) shows why a single exponential suffices above the threshold and why a second rate suffices at equality.
5. [Reversing hidden states](reversal.md) explains the scope of the physical interpretation. Permitting a hidden variable that changes sign under reversal changes the conclusion.

6. [Discounted conditional transforms](rare-clicks.md) localize the cost to short gaps. A [slow pair of states and a fast ring](rare-simulator.md) attain the matching order as efficiency decreases.

[Reproduce the finite examples](../verification/README.md) · [Study the argument](../learning/README.md)

## When a digital clock hides the entropy cost

For a clock that rounds each gap down to multiples of c/B, the threshold for a quadratic simulation cost depends on whether c is commensurate with a cycle. Half-period bins can erase the entire leading cost. [Proof](clock-bins.md) · [Calculation](../verification/check_clock_bins.py)
