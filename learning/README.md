# From a click record to a bound on hidden entropy

[Project overview](../README.md) · [Thirty milestones](MILESTONES.md) · [Theorem and proof route](../science/README.md) · [Numerical checks](../verification/README.md)

Imagine receiving the times of successive clicks from a qubit detector. There are no labels on the clicks. Playing a long stationary record backward leaves its statistics unchanged. Yet the distribution of the time between clicks contains a succession of bright and dark fringes. How much entropy must a classical model produce to reproduce them?

## A starting point in stochastic thermodynamics

Use Udo Seifert, [*Universal bounds on entropy production from fluctuating coarse-grained trajectories*](https://arxiv.org/abs/2512.07772v1), arXiv:2512.07772v1 (2025). The [review PDF](https://arxiv.org/pdf/2512.07772v1) introduces stationary flows, counting statistics and waiting times in a common framework. Four short passages suffice.

| Passage | Idea to bring here | Next step |
| --- | --- | --- |
| §II, Eqs. (1) and (6) | Compare stationary flows and specify how a path reverses. | [Choose the hidden-state convention](../science/reversal.md) |
| §III.C, Eq. (16) | Characterize tick precision by the variance of a long count divided by its mean. | [See what two gap moments miss](../science/qubit.md#missed-detections) |
| §III.D, Eq. (19) | The review presents a conjecture about coherent oscillations. This project does not use it as a bound. | [Control a measured transform directly](../science/bound.md) |
| §V, Eqs. (27)–(33) | Keep the identities and order of observed transitions along with the elapsed time. | [Remove the labels and allow directional marks](../science/README.md#experiment-and-comparison) |

## Translate the observation model

Seifert's state probability and jump rate, $`p_i`$ and $`k_{ij}`$, become $`\pi_i`$ and $`Q_{ij}`$ here for distinct states. Their product is the stationary flow. Pair the two directions of each edge in Eq. (1) to obtain the entropy rate $`\sigma`$. Divide by the stationary click rate $`\nu`$ to get the cost in nats per click. Ordinary reversal here leaves every hidden state unchanged.

The counted rates form a matrix $`M`$. A state can click without moving, and a jump can be audible in just one direction. The full state generator combines the silent and counted channels. While waiting for the next click, evolve only the probability that has survived without a count.

```math
T=Q-M,\qquad
r=M\mathbf 1,\qquad
\alpha=\pi M/\nu,\qquad
p(t)=\alpha e^{Tt}r .
```

The row $`\alpha`$ describes the state just after a typical click. The column $`r`$ supplies the click rate at the end of the silent interval. The result is one stationary gap density. In §V the observer can identify a transition and its reversed counterpart. Here neither identity is supplied. Even if the classical model retains memory between gaps, the formula remains valid for one gap.

## Try a detector that misses half the jumps

Use frequency 64 in units of the ideal jump rate. A detected jump prepares the qubit in the bright state. The drive rotates it away and back. An unregistered jump also resets it, so the elapsed time until the next detection adds up a random number of ideal gaps.

The [qubit calculation](../science/qubit.md) gives mean gap 2 and squared coefficient of variation about 1.00024. A reversible mixture matches both. To see where the models differ, score a gap positively when the cosine is positive, negatively when it is negative, and suppress very short intervals.

```math
W(t)=(1-e^{-t})\,\mathrm{sgn}(\cos 64t).
```

The [numerical example](../verification/README.md#a-finite-example) gives a mean score of about 0.242318. Since the score lies between minus one and one, a total variation error of 0.05 changes its mean by at most 0.10. The remaining signal forces at least about 7.21 nats per click through the [finite-frequency inequality](../science/bound.md#a-finite-frequency-certificate). This calculation uses a population mean. Estimating it from dependent observations would require a sampling analysis.

## When a fast oscillator can spend most of its time idle

Imagine doubling the frequency while quartering the efficiency. A fast classical clock running continuously through all the missed jumps would be costly. But the measurement only asks for the time to the next **registered** click. On most intervals the [two slow states](../science/rare-simulator.md#the-slow-block) suffice. Only a fraction proportional to efficiency visits the fast ring. Halving that fraction twice offsets the fourfold cost of faster motion.

Why can another model not save even more? Start with the conditional waiting times in Seifert §V, then forget the transition identities. The [discounted transform](../science/rare-clicks.md#localizing-the-transform-bound) weights a gap by how short it is. Its derivative samples both the past and the future around an ordinary time. Each direction supplies a weight for the other's differences across hidden transitions. The [resulting score](../science/rare-clicks.md#detecting-the-small-oscillatory-signal) bounds the cost of reproducing the small oscillatory signal without knowing the hidden state count.

## What the proofs add

The [first eleven milestones](MILESTONES.md#background-and-preliminaries) assemble the source and the simulator. The [remaining nineteen](MILESTONES.md#narrative-and-innovation) explain why two calculations give the same error threshold. At fixed efficiency $`\eta`$, the threshold is $`2\eta/[\pi(1+\eta)]`$, about 0.2122 when half the jumps are detected.

First, [conditional transforms](../science/bound.md) control the change in the gap spectrum through the hidden current and traffic. Resolving the fringes forces entropy per click to grow quadratically with frequency. A [bidirectional ring](../science/ring.md) supplies the matching order at fixed positive error below threshold and even at zero error for fixed imperfect detection. At perfect detection, exact matching fails because the ideal gap density has isolated zeros at positive times.

Second, the [equilibrium approximation](../science/threshold.md) gains just enough accuracy from a rare fast component to reach the threshold itself. Allowing a hidden direction to reverse also changes the conclusion, as the [two-layer example](../science/reversal.md#a-hidden-direction-changes-the-answer) shows. The [research references](../references/RELATED_WORK.md) identify the prior ingredients and distinguish them from these arguments.

## When a digital clock hides the entropy cost

Why is a half-period bin special? Integrate a cosine over one bin before taking its absolute value. Compare the answer with averaging its absolute value first.

[Starting result](../science/bound.md) · [Solution](../science/clock-bins.md) · [Finite example](../verification/check_clock_bins.py)
