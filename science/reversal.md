# Which time reversal is being tested?

[Theorem](README.md) · [Classical bound](bound.md) · [Related work](../references/RELATED_WORK.md)

The observed stationary qubit clicks are reversible. Yet at fixed efficiency below one, an ordinary finite Markov model reproducing their gap law must produce large entropy per click at high frequency. [Decreasing efficiency](rare-clicks.md) can instead make this cost vanish. These statements concern different levels of description.

## Even states

If reversal leaves every hidden state unchanged, every stationary flow is compared with the flow along the opposite edge. In this setting zero entropy production forces ordinary detailed balance. The [gap inequality](bound.md) tests this model class without assuming that the markings themselves are symmetric.

There is no need to assign the inferred entropy to the measurement apparatus. The drive, monitoring environment, reset of a physical detector and an observer's recording costs have no thermodynamic budget in the specified quantum model. The result constrains competing stochastic descriptions. It does not measure the quantum apparatus's heat or prove that the qubit operates for free.

## A hidden direction changes the answer

Suppose time reversal may swap the two values of a direction variable. The following construction shows exactly why a parity convention is needed. Start with any irreducible classical reset model $`Q=T+r\alpha`$ from the [ring construction](ring.md). Its stationary row is $`\pi`$ and $`\nu=\pi r`$. Write $`P=\mathrm{diag}(\pi)`$ and define

```math
T^*=P^{-1}T^\top P,\quad
\ell=\nu P^{-1}\alpha^\top,\quad
\beta=r^\top P/\nu .
```

Since $`\pi T=-\nu\alpha`$, one has $`T^*\mathbf1=-\ell`$. The reverse reset law satisfies

```math
\beta e^{T^*t}\ell
=r^\top e^{T^\top t}\alpha^\top
=\alpha e^{Tt}r .
```

Make two layers. Within them use the silent dynamics $`T`$ and $`T^*`$. Each click flips the layer and redraws the state there. The full generator and invariant row are

```math
\widetilde Q=
\begin{pmatrix}T&r\beta\\ \ell\alpha&T^*\end{pmatrix},
\qquad \widetilde\pi=(\pi/2,\pi/2).
```

The block row sums vanish, and stationarity follows from $`\pi\ell=\pi r=\nu`$ and $`\pi T^*=-\nu\beta`$. The gaps are independent with the same law in either layer, since the initial state is freshly drawn and the two densities coincide.

Let $`\mathcal R`$ exchange layers at fixed internal index. A silent transition in one layer has the same stationary flow as its reverse in the other. For clicks from the first layer to the second, the flow is $`\pi_i r_i r_j\pi_j/(2\nu)`$, symmetric in $`i,j`$. In the opposite block it is $`\nu\alpha_i\alpha_j/2`$, also symmetric. Thus for every pair

```math
\widetilde\pi_x\widetilde Q_{xy}
=\widetilde\pi_{\mathcal R y}
 \widetilde Q_{\mathcal R y,\mathcal R x}.
```

The exit rates agree under the swap as well. The hidden path law is reversible **with this involution**, including the click labels. It has zero relative entropy rate against that reversal. The ordinary even-state entropy used in the theorem need not vanish. This explicit distinction prevents interpreting the cost law as a restriction on all classical systems with momentum or other odd variables.
