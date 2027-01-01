# Classical Cost of Quantum Clicks

**Can a click record that looks identical backward and forward force a classical model to produce entropy?**

Yes. A continuously monitored qubit produces exactly such a record. Even an equilibrium model can reproduce the mean and variance of its waiting times. Reproducing the fine oscillations in the **distribution** of those times can cost arbitrarily much entropy per click.

## How much timing information does equilibrium miss?

With rare detections, the best low-dissipation model loses a sharp amount of log likelihood per registered gap, giving a crossover at inverse efficiency for independent gaps.

[Read the argument](science/information-per-gap.md) · [Check the example](verification/check_information_per_gap.py)

Run `python3 verification/check_information_per_gap.py` from the repository root.

## What changes when clicks become rare?

Let the ideal oscillation frequency $`B`$ grow and the detector efficiency $`\eta`$ fall. For any power-law decrease, the minimum entropy production per registered click for **exact classical simulation** scales as $`\Theta(\eta B^2)`$.

| Efficiency | Cost per registered click |
| --- | --- |
| $`1/B`$ | Grows linearly in the frequency |
| $`1/B^2`$ | Stays bounded above and away from zero |
| $`1/B^3`$ | Vanishes as the inverse frequency |

Most gaps are long. The [exact simulator](science/rare-simulator.md) spends most of its time in two slow states and runs a fast ring on only a small fraction of gaps. The [matching lower bound](science/rare-clicks.md) discounts long gaps and shows that no finite Markov simulator can save another order by concentrating its motion into even rarer intervals. The result also holds for gap errors bounded by a fixed multiple of efficiency smaller than $`2/\pi`$.

## The dividing line at fixed efficiency

Measure time in units of the mean gap at perfect detection. Let $`B`$ be the ideal oscillation frequency in these units and $`\eta`$ the probability of recording each jump. Compare the distribution of one gap between consecutive registered clicks in total variation. The critical error is

```math
D_\eta=\frac{2\eta}{\pi(1+\eta)}.
```

For fixed efficiency and fixed positive error, as the drive frequency grows, the minimum cost has two regimes.

| Allowed error | Classical entropy production per click |
| --- | --- |
| Below $`D_\eta`$ | Grows as $`\Theta(B^2)`$ |
| At or above $`D_\eta`$ | Exactly zero for all sufficiently large $`B`$ |

At **50% efficiency** the threshold is **21.22%**. A concrete calculation at $`B=64`$ shows that a classical model within 5% error needs at least about **7.21 nats per click**. This is a lower bound at that frequency. The optimal quadratic prefactor remains open.

## Why a reversible record can be costly

After each jump, the qubit starts rotating again from the same state. The chance of detecting the next jump rises and falls with that motion. Independent missed detections weaken the oscillations while preserving a measurable contrast.

A bounded score assigns opposite signs to gaps in successive bright and dark half-periods. We bound its expectation using the forward and backward waiting laws of the hidden chain. The bound holds for any finite number of classical states, even if a click depends on the direction of a transition or the hidden state remembers earlier gaps.

A bidirectional ring with adjusted transition rates attains the quadratic order. At fixed imperfect efficiency it can even reproduce the complete stationary click process **exactly** at sufficiently high frequency, using $`O_\eta(B)`$ states. At perfect detection the gap density has isolated zeros, ruling out exact simulation by any finite chain.

**Scope.** The rivals are stationary, time-homogeneous Markov jump processes with states unchanged by time reversal. We charge entropy production of their underlying state dynamics per registered click. A [hidden direction that flips under reversal](science/reversal.md) changes the result. The theorem places no energy estimate on the qubit's drive or detector.

## Read the argument

| Question | Start here |
| --- | --- |
| What assumptions and limits enter the theorem? | [Statement and comparison model](science/README.md) |
| What survives missed detections? | [The qubit waiting law](science/qubit.md) |
| How can one gap statistic certify a cost? | [Transform bound and timing score](science/bound.md) |
| How do positive rates reproduce the fringes? | [Exact ring construction](science/ring.md) · [Rare detections](science/rare-clicks.md) |
| Why does equality allow zero cost? | [Two-rate equilibrium model](science/threshold.md) |
| How does this fit earlier work? | [Related research](references/RELATED_WORK.md) |
| Where should I begin studying? | [Reading guide](learning/README.md) · [30 milestones](learning/MILESTONES.md) |

## Reproduce the examples

```sh
python -m pip install -r verification/requirements.txt
python verification/verify.py
```

The [verification guide](verification/README.md) describes the tests, numerical tolerances and limits of the evidence.

## When a digital clock hides the entropy cost

For a clock that rounds each gap down to multiples of c/B, the threshold for a quadratic simulation cost depends on whether c is commensurate with a cycle. Half-period bins can erase the entire leading cost.

[Proof and scope](science/clock-bins.md) · [Reproduce the calculation](verification/README.md#clock-bins)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
